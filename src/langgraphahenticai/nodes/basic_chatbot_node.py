from src.langgraphahenticai.state.state import State

class BasicChatbotNode:
    def __init__(self, model):
        self.llm = model

    def process(self,state:State) -> dict:
        """
        processes the input state and generates a chatbot response
        """
        return {"messages" : self.llm.invoke(state["messages"])}
        