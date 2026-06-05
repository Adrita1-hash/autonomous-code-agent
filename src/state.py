from typing import TypedDict, Optional

class AgentState(TypedDict):
    original_code: str       # The raw, legacy code inputted by the user
    current_code: str        # The code currently generated/updated by the AI
    retrieved_docs: str      # Context retrieved from our ChromaDB vector store
    error_logs: Optional[str]# Syntax or evaluation errors caught by the reviewer
    iteration_count: int     # Loop counter to prevent infinite fixing loops