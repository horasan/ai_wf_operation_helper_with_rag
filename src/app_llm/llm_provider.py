from dotenv import load_dotenv
import os
from openai import OpenAI
import getpass
from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field
from typing import Optional
from typing import TypedDict, Annotated, Literal

class NodeRouterOutput(BaseModel):
    """This class is the output structure for NODE_ROUTER"""
    batch_name: str = Field(description="Name of the batch to check from user query")
    error_text: str = Field(description="Error text from user query.")

class NodeAggregatorOutput(BaseModel):
    """This class is the output structure for NODE_AGGREGATOR"""
    recommended_action: str = Field(description="Recommended action for the batch failure. Can be 'restart_from_current_state', 'restart_from_beginning', or 'finish_batch'.")
    reasoning: str = Field(description="Reasoning for the recommended action.")
    confidence: str = Field(description="Confidence score (0-100%) for the recommended action.")


class LLMProvider:

    llm_client = None
    llm_client_for_node_router = None
    llm_client_for_node_aggregator = None

    def __init__(self) -> None:
        self.prepare_llm_client()
        self.prepare_llm_client_for_node_router()
        self.prepare_llm_client_for_node_aggregator()


    def prepare_llm_client(self):
        load_dotenv()

        OpenAI_API_KEY = os.getenv("OPENAI_API_KEY")

        if not OpenAI_API_KEY:
            raise ValueError("OpenAI_API_KEY is not set in the .env file.")

        self.llm_client = init_chat_model("gpt-4o-mini", model_provider="openai")

    def get_llm_client(self):
        return self.llm_client

    def prepare_llm_client_for_node_router(self):
        load_dotenv()

        if not os.environ.get("OPENAI_API_KEY"):
            raise ValueError("OpenAI_API_KEY is not set in the .env file.")

        llm_chat_model = init_chat_model("gpt-4o-mini", model_provider="openai")
        self.llm_client_for_node_router = llm_chat_model.with_structured_output(NodeRouterOutput)

    def get_llm_client_for_node_router(self):
        return self.llm_client_for_node_router

    def prepare_llm_client_for_node_aggregator(self):
        load_dotenv()

        if not os.environ.get("OPENAI_API_KEY"):
            raise ValueError("OpenAI_API_KEY is not set in the .env file.")

        llm_chat_model = init_chat_model("gpt-4o-mini", model_provider="openai")
        self.llm_client_for_node_aggregator = llm_chat_model.with_structured_output(NodeAggregatorOutput)

    def get_llm_client_for_node_aggregator(self):
        return self.llm_client_for_node_aggregator
