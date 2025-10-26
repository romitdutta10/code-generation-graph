from src.state.shared_state import State
from langchain_core.messages import HumanMessage,SystemMessage


class Generator:
    def __init__(self, model):
        self.llm = model

    def process(self, state: State):
        """LLM generates a code"""


        print("Generating the code...")

        if state.get("feedback"):
            print("Taking into account the feedback...")
            print(state["feedback"])
            msg = self.llm.invoke(
                f"Write a code about {state['topic']} but take into account the feedback: {state['feedback']}"
            )
        else:
            print("Generating initial code...")
            msg = self.llm.invoke(f"Write a code about {state['topic']}")
        return {"code": msg.content}
