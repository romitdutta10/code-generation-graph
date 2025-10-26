
from langgraph.graph import StateGraph, START, END


from src.models.base_models import Feedback

from src.nodes.evaluator import Evaluator
from src.nodes.generate import Generator
from src.state.shared_state import State
from langgraph.types import Send

class GraphBuilder:
   def __init__(self, model):
       self.llm = model

   def build_graph(self):
        print("Building the code generation graph...")
        # Build workflow
        optimizer_builder = StateGraph(State)

        planner = self.llm.with_structured_output(Feedback)

        generator = Generator(self.llm)
        evaluator = Evaluator(planner)

        # Add the nodes
        optimizer_builder.add_node("llm_call_generator", generator.process)
        optimizer_builder.add_node("llm_call_evaluator", evaluator.process)

        # Conditional edge function to route back to joke generator or end based upon feedback from the evaluator
        def route_joke(state: State):
            """Route back to joke generator or end based upon feedback from the evaluator"""

            print("Routing based on evaluation...")
            print(f"Optimized or not: {state['optimized_or_not']}")

            if state["optimized_or_not"] == "optimized":
                return "Accepted"
            elif state["optimized_or_not"] == "not_optimized":
                return "Rejected + Feedback"

        # Add edges to connect nodes
        optimizer_builder.add_edge(START, "llm_call_generator")
        optimizer_builder.add_edge("llm_call_generator", "llm_call_evaluator")
        optimizer_builder.add_conditional_edges(
            "llm_call_evaluator",
            route_joke,
            {  # Name returned by route_joke : Name of next node to visit
                "Accepted": END,
                "Rejected + Feedback": "llm_call_generator",
            },
        )

        return optimizer_builder

        # Compile the workflow
        optimizer_workflow = optimizer_builder.compile()
        # Show the workflow
        display(Image(optimizer_workflow.get_graph().draw_mermaid_png()))
        

if __name__ == "__main__":
    GraphBuilder().build_graph()