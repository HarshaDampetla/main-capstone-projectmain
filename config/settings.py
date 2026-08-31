"""
Application Settings and Configuration Management.
Externalizes all environment variables and configuration parameters (NFR-01, NFR-04).
"""

from typing import Optional
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    # API Keys (Protected, Never hard-coded)
    gemini_api_key: Optional[str] = Field(default=None, alias="GEMINI_API_KEY")
    groq_api_key: Optional[str] = Field(default=None, alias="GROQ_API_KEY")

    # Generation LLM Settings
    primary_llm_model: str = Field(default="gemini-3.7-flash", alias="PRIMARY_LLM_MODEL")
    secondary_llm_model: str = Field(default="gemini-3.6-flash", alias="SECONDARY_LLM_MODEL")
    tertiary_llm_model: str = Field(default="llama-3.3-70b-versatile", alias="TERTIARY_LLM_MODEL")
    fallback_llm_model: str = Field(default="gemini-3.6-flash", alias="FALLBACK_LLM_MODEL")

    # Evaluation & Judge LLM Settings
    primary_judge_llm: str = Field(default="gemini-3.5-flash-lite", alias="PRIMARY_JUDGE_LLM")
    secondary_judge_llm: str = Field(default="llama-3.3-70b-versatile", alias="SECONDARY_JUDGE_LLM")
    eval_judge_model: str = Field(default="gemini-3.5-flash-lite", alias="EVAL_JUDGE_MODEL")
    use_deterministic_fallback: bool = Field(default=True, alias="USE_DETERMINISTIC_FALLBACK")

    llm_temperature: float = Field(default=0.0, alias="LLM_TEMPERATURE")
    llm_max_retries: int = Field(default=3, alias="LLM_MAX_RETRIES")
    llm_retry_delay: float = Field(default=2.0, alias="LLM_RETRY_DELAY")

    # Embedding & Vector Database Settings
    embedding_model_name: str = Field(default="BAAI/bge-small-en-v1.5", alias="EMBEDDING_MODEL_NAME")
    vector_db_type: str = Field(default="chroma", alias="VECTOR_DB_TYPE")
    vector_db_dir: str = Field(default="data/processed/chroma_db", alias="VECTOR_DB_DIR")

    # Retrieval & Reranker Hyperparameters
    bm25_top_k: int = Field(default=15, alias="BM25_TOP_K")
    vector_top_k: int = Field(default=15, alias="VECTOR_TOP_K")
    rerank_top_k: int = Field(default=4, alias="RERANK_TOP_K")
    rrf_k_constant: int = Field(default=60, alias="RRF_K_CONSTANT")
    reranker_model_name: str = Field(
        default="cross-encoder/ms-marco-MiniLM-L-6-v2", 
        alias="RERANKER_MODEL_NAME"
    )
    rerank_score_threshold: float = Field(default=0.20, alias="RERANK_SCORE_THRESHOLD")
    abstention_threshold: float = Field(default=0.30, alias="ABSTENTION_THRESHOLD")

    # Feature Toggles (Centrally managed per section 10)
    enable_query_transformation: bool = Field(default=True, alias="ENABLE_QUERY_TRANSFORMATION")
    enable_hybrid_search: bool = Field(default=True, alias="ENABLE_HYBRID_SEARCH")
    enable_reranker: bool = Field(default=True, alias="ENABLE_RERANKER")
    enable_obligation_routing: bool = Field(default=True, alias="ENABLE_OBLIGATION_ROUTING")
    enable_agentic_fallback: bool = Field(default=True, alias="ENABLE_AGENTIC_FALLBACK")

    # Logging & Paths
    app_env: str = Field(default="development", alias="APP_ENV")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")
    mask_pii_logs: bool = Field(default=True, alias="MASK_PII_LOGS")
    raw_data_dir: str = Field(default="data/raw", alias="RAW_DATA_DIR")
    golden_eval_path: str = Field(default="data/golden_eval_set.json", alias="GOLDEN_EVAL_PATH")
    reports_dir: str = Field(default="reports", alias="REPORTS_DIR")

    @property
    def is_api_key_set(self) -> bool:
        """Check if GEMINI_API_KEY is configured and not default placeholder."""
        if not self.gemini_api_key:
            return False
        placeholder_values = ["your_gemini_api_key_here", "placeholder", "test", ""]
        return self.gemini_api_key.strip() not in placeholder_values


settings = Settings()
