"""
End-to-End Compliance RAG Pipeline Orchestrator.
Connects Ingestion, Query Transformation, Hybrid Search, RRF Fusion, Reranking, Generation, and Guardrails.
"""

from pathlib import Path
from typing import List, Dict, Any, Optional
from config.settings import settings
from src.ingestion.parser import DocumentParser
from src.ingestion.chunker import ClauseAwareChunker, DocumentChunk
from src.ingestion.embedder import LocalEmbeddingModel
from src.ingestion.indexer import VectorStoreIndexer
from src.retrieval.query_transformer import QueryTransformer, TransformedQuery
from src.retrieval.bm25_retriever import BM25Retriever
from src.retrieval.vector_retriever import VectorRetriever
from src.retrieval.fusion import ReciprocalRankFusion
from src.retrieval.reranker import CrossEncoderReranker
from src.retrieval.router import ObligationRouter
from src.generation.schemas import ComplianceResponse
from src.generation.generator import GroundedGenerator
from src.generation.guardrails import ComplianceGuardrail
from src.core.logging import get_logger
from src.core.feature_toggles import feature_toggles

logger = get_logger("pipeline")


class ComplianceRAGPipeline:
    """Master orchestrator for the Insurance Regulatory Compliance Assistant."""

    def __init__(
        self,
        raw_data_dir: Optional[str] = None,
        vector_db_dir: Optional[str] = None,
        embedder: Optional[LocalEmbeddingModel] = None
    ):
        self.raw_data_dir = Path(raw_data_dir or settings.raw_data_dir)
        self.parser = DocumentParser()
        self.chunker = ClauseAwareChunker()
        self.embedder = embedder or LocalEmbeddingModel()
        self.indexer = VectorStoreIndexer(persist_dir=vector_db_dir, embedder=self.embedder)
        
        # Retrieval components
        self.query_transformer = QueryTransformer()
        self.bm25_retriever = BM25Retriever()
        self.vector_retriever = VectorRetriever(indexer=self.indexer)
        self.fusion = ReciprocalRankFusion()
        self.reranker = CrossEncoderReranker()
        self.router = ObligationRouter()

        # Generation components
        self.generator = GroundedGenerator()
        self.guardrail = ComplianceGuardrail()

        # Chunks cache
        self.all_chunks: List[DocumentChunk] = []

    def ensure_bm25_indexed(self):
        """Ensures BM25 in-memory index is populated even if vector store is pre-indexed on disk."""
        if not self.bm25_retriever.chunks:
            if not self.all_chunks:
                parsed_docs = self.parser.parse_directory(self.raw_data_dir)
                self.all_chunks = self.chunker.chunk_documents(parsed_docs)
            self.bm25_retriever.index(self.all_chunks)

    def ingest_and_index(self, force_reload: bool = False) -> int:
        """Parses markdown corpus, creates hierarchical chunks, and indexes into Chroma & BM25."""
        logger.info(f"Starting corpus ingestion from {self.raw_data_dir}")
        parsed_docs = self.parser.parse_directory(self.raw_data_dir)
        self.all_chunks = self.chunker.chunk_documents(parsed_docs)

        # Index in Vector Store
        count = self.indexer.index_chunks(self.all_chunks)

        # Index in BM25
        self.bm25_retriever.index(self.all_chunks)

        logger.info(f"Ingestion and Indexing complete. Indexed {count} chunks.")
        return count

    def retrieve(self, query: str) -> Dict[str, Any]:
        """
        Executes complete hybrid retrieval flow:
        Transform -> (BM25 + Vector) -> RRF Fusion -> CrossEncoder Reranking
        """
        # Ensure BM25 has loaded the corpus in memory
        self.ensure_bm25_indexed()

        # 1. Query Transformation (AC-07)
        if feature_toggles.is_enabled("query_transformation"):
            t_query = self.query_transformer.transform(query)
            search_query = t_query.expanded_query
        else:
            search_query = query

        # 2. Obligation Routing (Optional Distinction Feature)
        domain_filter = None
        if feature_toggles.is_enabled("obligation_routing"):
            domain_filter = self.router.route(query)

        # 3. Hybrid Search (AC-03)
        if feature_toggles.is_enabled("hybrid_search"):
            bm25_candidates = self.bm25_retriever.query(search_query, top_k=settings.bm25_top_k)
            vector_candidates = self.vector_retriever.query(search_query, top_k=settings.vector_top_k)
            fused_candidates = self.fusion.fuse(
                bm25_results=bm25_candidates,
                vector_results=vector_candidates,
                top_k=12
            )
        else:
            # Dense only fallback
            fused_candidates = self.vector_retriever.query(search_query, top_k=12)

        # 4. Neural Cross-Encoder Reranking (AC-04)
        if feature_toggles.is_enabled("reranker"):
            final_contexts = self.reranker.rerank(
                query=search_query,
                candidates=fused_candidates,
                top_k=settings.rerank_top_k
            )
        else:
            final_contexts = fused_candidates[:settings.rerank_top_k]

        top_score = final_contexts[0]["score"] if final_contexts else 0.0

        return {
            "query": query,
            "search_query": search_query,
            "contexts": final_contexts,
            "top_score": top_score,
            "domain": domain_filter
        }

    def ask(
        self,
        query: str,
        model_override: Optional[str] = None
    ) -> ComplianceResponse:
        """End-to-end question answering returning validated ComplianceResponse."""
        retrieval_output = self.retrieve(query)
        contexts = retrieval_output["contexts"]
        top_score = retrieval_output["top_score"]

        # Check early abstention before LLM call to save cost if score is near zero
        if top_score < 0.05 or not contexts:
            empty_resp = ComplianceResponse(
                query=query,
                applicable_rule="N/A - Out of Scope",
                answer="I must abstain from answering this question as no relevant insurance regulations were found in the knowledge base.",
                citations=[],
                confidence_score=0.0,
                is_abstention=True,
                abstention_reason="No relevant context retrieved from the regulatory corpus."
            )
            return self.guardrail.validate_and_guard(empty_resp, contexts, top_retrieval_score=0.0)

        # Generate response using Gemini
        raw_resp = self.generator.generate(
            query=query,
            retrieved_contexts=contexts,
            model_override=model_override
        )

        # Apply compliance guardrails (abstention threshold, citations, disclaimer)
        final_resp = self.guardrail.validate_and_guard(
            response=raw_resp,
            retrieved_contexts=contexts,
            top_retrieval_score=top_score
        )

        return final_resp
