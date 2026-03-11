from typing import TypedDict, List, Optional


class RAGState(TypedDict):
    query: str
    history: List[dict]
    route: str
    sql_result: Optional[str]
    vector_chunks: Optional[List]
    context: Optional[str]
    answer: str
