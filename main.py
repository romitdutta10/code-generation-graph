from langchain_openai import ChatOpenAI
from src.graph.graph_builder import GraphBuilder
from IPython.display import Image, display


from dotenv import load_dotenv
from pathlib import Path
load_dotenv()

def main():
    print("Hello from code-generation!")
    llm = ChatOpenAI(temperature=0, model_name="gpt-4o-mini")

    optimizer_builder = GraphBuilder(llm).build_graph()

    # Compile the workflow
    optimizer = optimizer_builder.compile()

    # Show the workflow
    display(Image(optimizer.get_graph().draw_mermaid_png()))
    # optimizer.get_graph().draw_mermaid_png(output_file_path="optimizer.png")
    # Invoke
    state = optimizer.invoke({"topic": "Write a Python function to compute Fibonacci numbers."})

    # Markdown(state["final_report"])
    output_file = Path.cwd() / "final_code.py"
    output_file.write_text(state.get("code", ""), encoding="utf-8")


if __name__ == "__main__":
    main()
