"""
Streamlit Web UI for Insurance Regulatory Compliance Assistant.
Good-to-Have Distinction Deliverable (Section 8.2).
Provides interactive question answering, clause citation inspection, and confidence telemetry.
"""

import sys
import os
import time
from pathlib import Path

# Ensure repo root is in python path
REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import streamlit as st
from src.pipeline import ComplianceRAGPipeline
from config.settings import settings

# Page setup
st.set_page_config(
    page_title="Insurance Regulatory Compliance Assistant",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Header styling
st.markdown("""
<style>
    .main-title { font-size: 2.2rem; font-weight: 700; color: #1E3A8A; margin-bottom: 0.2rem; }
    .sub-title { font-size: 1.0rem; color: #4B5563; margin-bottom: 1.5rem; }
    .citation-card { background-color: #F3F4F6; border-left: 4px solid #2563EB; padding: 12px; border-radius: 4px; margin-bottom: 10px; }
    .metric-badge { display: inline-block; padding: 4px 10px; border-radius: 12px; font-size: 0.85rem; font-weight: 600; }
    .badge-abstain { background-color: #FEE2E2; color: #991B1B; }
    .badge-grounded { background-color: #DCFCE7; color: #166534; }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def get_pipeline():
    """Initializes and caches the compliance RAG pipeline."""
    pipe = ComplianceRAGPipeline()
    if pipe.indexer.count() == 0:
        pipe.ingest_and_index()
    return pipe


def main():
    st.markdown('<div class="main-title">🛡️ Insurance Regulatory Compliance Assistant</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Grounded Retrieval-Augmented Compliance Engine (Business Case: AAIE_018_INS)</div>', unsafe_allow_html=True)

    pipeline = get_pipeline()

    # Sidebar controls
    with st.sidebar:
        st.header("⚙️ System Configuration")
        st.info("Stack: LangChain + Google Gemini + BGE Embeddings + ChromaDB + RRF + Cross-Encoder")

        st.subheader("📚 Corpus Status")
        doc_count = len(list(Path("data/raw").glob("*.md"))) if Path("data/raw").exists() else 0
        st.metric("Raw Regulations", f"{doc_count} docs")
        st.metric("Indexed Chunks", f"{pipeline.indexer.count()} clauses")

        if st.button("🔄 Re-index Synthetic Corpus"):
            with st.spinner("Re-indexing corpus into Chroma & BM25..."):
                count = pipeline.ingest_and_index(force_reload=True)
                st.success(f"Successfully indexed {count} clause chunks!")

        st.divider()
        st.subheader("🧪 Feature Toggles")
        st.checkbox("Query Transformation", value=True, disabled=True)
        st.checkbox("Hybrid BM25 + Vector Search", value=True, disabled=True)
        st.checkbox("Cross-Encoder Reranker", value=True, disabled=True)
        st.checkbox("Obligation Routing", value=True, disabled=True)

    # Preset questions
    sample_queries = [
        "What is the statutory resolution timeline for a general non-claim customer grievance?",
        "What disclosures are required at point of sale regarding the Free Look Period?",
        "Within how many hours must a confirmed cybersecurity incident or data breach be reported?",
        "What is the mandatory premium threshold for requiring full KYC documentation under AML rules?",
        "What are the maritime shipping insurance salvage value calculation formulas under the Admiralty Act of 1891? (Test Abstention)"
    ]

    selected_sample = st.selectbox(
        "💡 Choose a sample compliance question or type your own below:",
        ["-- Select a sample query --"] + sample_queries
    )

    query_input = st.text_area(
        "Enter Compliance Question:",
        value="" if selected_sample == "-- Select a sample query --" else selected_sample,
        placeholder="e.g., What is the turnaround time for communicating a decision on a life insurance underwriting proposal?",
        height=90
    )

    if st.button("🔍 Evaluate Compliance Requirement", type="primary"):
        if not query_input.strip():
            st.warning("Please enter a question.")
            return

        with st.spinner("Executing Hybrid Retrieval (BM25 + Vector), RRF Fusion, Cross-Encoder Reranking & Gemini Grounded Generation..."):
            start_t = time.time()
            response = pipeline.ask(query_input)
            latency = time.time() - start_t

        st.divider()

        # Display results
        if response.is_abstention:
            st.error(f"🛑 **STATUS: ABSTAINED (OUT-OF-SCOPE / INSUFFICIENT CONTEXT)**")
            st.markdown(f"**Reason:** {response.abstention_reason or 'No supporting regulatory clause found in the knowledge base.'}")
            st.markdown(f"**Assistant Response:** {response.answer}")
        else:
            col1, col2 = st.columns([3, 1])
            with col1:
                st.success("✅ **STATUS: VERIFIED & GROUNDED IN REGULATORY CORPUS**")
                st.markdown(f"### 📜 Applicable Rule / Policy\n**{response.applicable_rule}**")
                st.markdown(f"### 📝 Synthesized Compliance Guidance\n{response.answer}")

                if response.timeline_or_threshold:
                    st.info(f"⏱️ **Statutory Timeline / Threshold:** **{response.timeline_or_threshold}**")

                if response.required_action:
                    st.warning(f"⚡ **Mandatory Action Required:** **{response.required_action}**")

            with col2:
                st.metric("Grounding Confidence", f"{response.confidence_score * 100:.0f}%")
                st.metric("Response Latency", f"{latency:.2f}s")
                st.metric("Citations Count", f"{len(response.citations)}")

            # Clause-Level Citations
            st.markdown("### 📑 Clause-Level Evidentiary Citations")
            if response.citations:
                for idx, c in enumerate(response.citations, 1):
                    with st.expander(f"📌 Citation {idx}: {c.document_name} ({c.section_id} > {c.clause_id})", expanded=True):
                        st.markdown(f"**Document:** `{c.document_name}` | **Clause ID:** `{c.clause_id}`")
                        st.markdown(f"> *\"{c.excerpt}\"*")
            else:
                st.write("No direct citations provided.")

        st.caption(f"🔒 **Disclaimer:** {response.disclaimer}")


if __name__ == "__main__":
    main()
