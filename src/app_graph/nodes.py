from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from app_graph.graph_state import WFGraphState
from app_utils.app_utils import GeneralUtils
from app_llm.llm_provider import LLMProvider
import json
from app_data.app_synthetic_data.batch_data_retriever import batch_historocal_data_retriever
from app_prompts.prompt_provider import NODE_ROUTER_SYSTEM_PROMPT, AGGREGATOR_SYSTEM_PROMPT

utils = GeneralUtils()
llmProvider = LLMProvider()


def NODE_ROUTER(state: WFGraphState):
    utils.print_n_from_left(source = "NODE_ROUTER", msg = "NODE_ROUTER executed.")
    calculated_next_node = "NONE"
    is_any_system_found = False
    
    llm_client = llmProvider.get_llm_client_for_node_router();

    messages = state["messages"]

    human_message = messages[-1].content

    for message in messages:
        if isinstance(message, SystemMessage):
            message.content = NODE_ROUTER_SYSTEM_PROMPT
            is_any_system_found = True

    if not is_any_system_found:
        router_system_message = SystemMessage(content=NODE_ROUTER_SYSTEM_PROMPT)
        messages = [router_system_message] + messages

    llm_client_response = llm_client.invoke(messages)

    new_state = {
        "batch_name": llm_client_response.batch_name,
        "error_text": llm_client_response.error_text
        }
    return new_state

def NODE_COLLECT_HISTORICAL_BATCH_DATA(state: WFGraphState):
    utils.print_n_from_left(source = "NODE_EMAILNODE_COLLECT_HISTORICAL_BATCH_DATA_CHECKER", msg = "NODE_COLLECT_HISTORICAL_BATCH_DATA executed.")
    existing_messages = state["messages"]
    batch_name = state["batch_name"]
    error_text = state["error_text"]

    batch_data_retriever = batch_historocal_data_retriever()
    historical_data = batch_data_retriever.retrieve_data(query=error_text, number_of_results=5)

    
    formatted_data = ""
    for item in historical_data:
        
        raw_text = item['text']

        # CUSTOMER_DAILY_UPDATE | 2025-02-11 00:21:00 | Process halted due to missing field RATE_CODE in table ACCOUNT_BALANCE | restart_from_current_state
        llm_ready_formatted_text = ""

        #split raw_text by | and get the 3. and 4. items
        split_text = raw_text.split("|")
        if len(split_text) >= 4:
            llm_ready_formatted_text = f"{split_text[2]} | {split_text[3]}"
        else:
            llm_ready_formatted_text = raw_text

        formatted_data += f"- {llm_ready_formatted_text}\n"

    new_state = {
        "formatted_rag_batch_data": formatted_data
    }

    return new_state

def NODE_AGGREGATOR(state: WFGraphState):
    utils.print_n_from_left(source = "NODE_AGGREGATOR", msg = "NODE_AGGREGATOR executed.")

    existing_messages = state["messages"]
    batch_name = state["batch_name"]
    error_text = state["error_text"]
    formatted_rag_batch_data = state["formatted_rag_batch_data"]
    
    llm_client = llmProvider.get_llm_client_for_node_aggregator()
    is_any_system_found = False
    
    # Format the prompt with dynamic data from the state
    formatted_aggregator_prompt = AGGREGATOR_SYSTEM_PROMPT.format(
        batch_name=batch_name,
        error_text=error_text,
        formatted_rag_batch_data=formatted_rag_batch_data
    )

    for message in existing_messages:
        if isinstance(message, SystemMessage):
            message.content = formatted_aggregator_prompt
            is_any_system_found = True

    if not is_any_system_found:
        system_message = SystemMessage(content=formatted_aggregator_prompt)
        existing_messages = [system_message] + existing_messages

    application_status_response = llm_client.invoke(existing_messages)
    
    #reasoning: {application_status_response.reasoning}\n
    ai_response_text = f"recommended_action: {application_status_response.recommended_action}\nconfidence: {application_status_response.confidence} "

    application_status_ai_response = AIMessage(content=ai_response_text)

    updated_messages = existing_messages + [application_status_ai_response]
    new_state = {"messages": updated_messages}  

    return new_state
    
    