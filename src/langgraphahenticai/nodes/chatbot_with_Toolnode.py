from src.langgraphahenticai.state.state import State

class ChatbotWithToolNode():
    def __init__(self,model):
        self.llm = model

    def process(self, state: State) -> dict:
        """
        Processes the input state and genarates a response with Tool Integration
        """

        user_input = state["messages"][-1] if state["messages"] else ""
        llm_response = self.llm.invoke([{"role":"user", "content" : user_input}])

        tools_response = f"Tool integraion for : '{user_input}'"

        return {"messages" : [llm_response, tools_response]}

    
    def create_chatbot(self, tools):
        """
        return a chatbot node function
        """

        llm_with_tools = self.llm.bind_tools(tools)

        def chatbot_node(state: State):
            """
            Chatbot logic for processing the input state and returning a response
            """

            return {"messages": [llm_with_tools.invoke(state["messages"])]}

        return chatbot_node 