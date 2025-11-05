from langgraph.graph import StateGraph, MessagesState, START, END
from src.graphs.nodes import get_chatbot_node


class MainGraph:
    def __init__(self):
        self.graph = self.build()

    def build(self):
        graph = StateGraph(MessagesState)
        
        graph.add_node("chatbot", get_chatbot_node)
        
        graph.add_edge(START, "chatbot")
        graph.add_edge("chatbot", END)
        
        return graph.compile()
        