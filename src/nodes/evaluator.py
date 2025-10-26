from langchain_core.messages import HumanMessage,SystemMessage

from src.models.base_models import Feedback
from src.state.shared_state import State

class Evaluator:
    def __init__(self, model):
        self.planner = model

    def process(self, state: State):
        """LLM evaluates the code"""

        print("Evaluating the code...")

        evaluation: Feedback = self.planner.invoke(f"Check if the code is optimized or not: {state['code']}")
        return {"optimized_or_not": evaluation.is_optimized, "feedback": evaluation.feedback}