
from langgraph.graph.message import add_messages
from typing import TypedDict, Annotated, Literal
from pydantic import Field
from pydantic import Field

class WFGraphState(TypedDict):

    messages: Annotated[list, add_messages]
    batch_name: str # Field(description="Name of the batch to check")
    error_text: str
    formatted_rag_batch_data: str
