import os
from pydantic import BaseModel
from dotenv import load_dotenv

class KeyManager(BaseModel):
    ANTHROPIC: str | None = ""
    GEMINI: str | None = ""
    OPENAI: str | None = ""
    PERPLEXITY: str | None = ""
    SEMANTIC_SCHOLAR: str | None = ""

    # Module specific keys
    IDEA_API_KEY: str | None = ""
    IDEA_BASE_URL: str | None = ""
    IDEA_MODEL: str | None = ""
    
    METHODS_API_KEY: str | None = ""
    METHODS_BASE_URL: str | None = ""
    METHODS_MODEL: str | None = ""
    
    ANALYSIS_API_KEY: str | None = ""
    ANALYSIS_BASE_URL: str | None = ""
    ANALYSIS_MODEL: str | None = ""
    
    PAPER_WRITING_API_KEY: str | None = ""
    PAPER_WRITING_BASE_URL: str | None = ""
    PAPER_WRITING_MODEL: str | None = ""
    
    PAPER_REVIEW_API_KEY: str | None = ""
    PAPER_REVIEW_BASE_URL: str | None = ""
    PAPER_REVIEW_MODEL: str | None = ""
    
    CITATION_API_KEY: str | None = ""
    CITATION_BASE_URL: str | None = ""
    CITATION_MODEL: str | None = ""
    
    CHECK_IDEA_API_KEY: str | None = ""
    CHECK_IDEA_BASE_URL: str | None = ""
    CHECK_IDEA_MODEL: str | None = ""

    def get_keys_from_env(self) -> None:

        load_dotenv()

        self.OPENAI           = os.getenv("OPENAI_API_KEY")
        self.GEMINI           = os.getenv("GOOGLE_API_KEY")
        self.ANTHROPIC        = os.getenv("ANTHROPIC_API_KEY") #not strictly needed
        self.PERPLEXITY       = os.getenv("PERPLEXITY_API_KEY") #only for citations
        self.SEMANTIC_SCHOLAR = os.getenv("SEMANTIC_SCHOLAR_KEY") #only for fast semantic scholar

        self.IDEA_API_KEY      = os.getenv("IDEA_API_KEY")
        self.IDEA_BASE_URL     = os.getenv("IDEA_BASE_URL")
        self.IDEA_MODEL        = os.getenv("IDEA_MODEL")

        self.METHODS_API_KEY   = os.getenv("METHODS_API_KEY")
        self.METHODS_BASE_URL  = os.getenv("METHODS_BASE_URL")
        self.METHODS_MODEL     = os.getenv("METHODS_MODEL")

        self.ANALYSIS_API_KEY  = os.getenv("ANALYSIS_API_KEY")
        self.ANALYSIS_BASE_URL = os.getenv("ANALYSIS_BASE_URL")
        self.ANALYSIS_MODEL    = os.getenv("ANALYSIS_MODEL")

        self.PAPER_WRITING_API_KEY = os.getenv("PAPER_WRITING_API_KEY")
        self.PAPER_WRITING_BASE_URL = os.getenv("PAPER_WRITING_BASE_URL")
        self.PAPER_WRITING_MODEL = os.getenv("PAPER_WRITING_MODEL")

        self.PAPER_REVIEW_API_KEY = os.getenv("PAPER_REVIEW_API_KEY")
        self.PAPER_REVIEW_BASE_URL = os.getenv("PAPER_REVIEW_BASE_URL")
        self.PAPER_REVIEW_MODEL = os.getenv("PAPER_REVIEW_MODEL")

        self.CITATION_API_KEY = os.getenv("CITATION_API_KEY")
        self.CITATION_BASE_URL = os.getenv("CITATION_BASE_URL")
        self.CITATION_MODEL = os.getenv("CITATION_MODEL")

        self.CHECK_IDEA_API_KEY = os.getenv("CHECK_IDEA_API_KEY")
        self.CHECK_IDEA_BASE_URL = os.getenv("CHECK_IDEA_BASE_URL")
        self.CHECK_IDEA_MODEL = os.getenv("CHECK_IDEA_MODEL")


    def __getitem__(self, key: str) -> str:
        return getattr(self, key)

    def __setitem__(self, key: str, value: str) -> None:
        setattr(self, key, value)
