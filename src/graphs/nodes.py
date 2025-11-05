from src.chains.chain import get_main_chain
from langgraph.graph import MessagesState
from langchain_core.messages import AIMessage

def get_chatbot_node(state: MessagesState):
    chain = get_main_chain()
    
    response = chain.invoke({'input': state["messages"][-1].content})
    state["messages"].append(AIMessage(content=response))
    return state