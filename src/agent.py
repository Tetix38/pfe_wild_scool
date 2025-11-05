from src.graphs.main_graph import MainGraph
from langchain_core.messages import HumanMessage

class Agent:

    def __init__(self):
        self.name = "Agent"
        
    def run(self):
        graph = MainGraph().build()
        while True:
            user_input = input("You: ")
            if user_input.lower() == "exit":
                break
            response = graph.invoke({"messages": [HumanMessage(content=user_input)]})
            print(response["messages"][-1].content)

def run_agent():
    agent = Agent()
    agent.run()