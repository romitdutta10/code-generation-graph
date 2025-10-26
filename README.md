# Code Generation with LangGraph and LangChain

This project implements an AI-powered code generation system using LangGraph and LangChain. The system employs an evaluator-optimizer design pattern where one LLM generates code while another evaluates and provides feedback in an iterative loop. This pattern is particularly effective for code generation as it ensures quality through continuous evaluation and refinement.

The evaluator-optimizer workflow is especially powerful when:
- Clear evaluation criteria exist for the generated code
- Iterative refinement can measurably improve the output
- LLM feedback can be effectively incorporated into subsequent generations

## Project Structure

```
├── src/
│   ├── graph/           # Graph building and workflow definitions
│   ├── models/          # Base models and data structures
│   ├── nodes/           # Graph nodes (generator, evaluator)
│   └── state/           # Shared state management
├── main.py              # Main application entry point
├── requirements.txt     # Project dependencies
└── pyproject.toml      # Project configuration
```

## Features

- Graph-based code generation workflow
- Automated code evaluation and optimization
- Support for multiple LLM providers (OpenAI, Groq)
- Interactive Jupyter notebook support
- Visual workflow representation using Mermaid diagrams

## Prerequisites

- Python 3.11 or higher
- uv package manager (recommended for faster dependency installation)

## Installation

1. First, install uv if you haven't already:
```bash
pip install uv
```

2. Clone the repository:
```bash
git clone <repository-url>
cd code-generation
```

3. Create and activate a virtual environment using uv:
```bash
uv venv
.venv/Scripts/activate  # On Windows
source .venv/bin/activate  # On Unix/MacOS
```

4. Install dependencies using uv:
```bash
uv pip install -r requirements.txt
```

5. Set up your environment variables:
Create a `.env` file in the project root with your API keys:
```env
OPENAI_API_KEY=your_openai_api_key
# Add other API keys as needed
```

## Usage

1. Run the main application:
```bash
python main.py
```

2. For interactive development, you can use the Jupyter notebook:
```bash
jupyter notebook 5-Evaluator-optimizer.ipynb
```

The system will:
1. Generate code based on your prompt
2. Evaluate the generated code
3. Optimize if necessary
4. Save the final code to `final_code.py`

## Project Components

- `GraphBuilder`: Constructs the workflow graph for code generation
- `Generator`: Handles code generation based on prompts
- `Evaluator`: Evaluates and provides feedback on generated code
- `State`: Manages shared state throughout the workflow

## Dependencies

- langchain
- langgraph
- langchain_community
- langchain_core
- langchain_groq
- langchain_openai
- IPython

## Contributing

Feel free to submit issues and enhancement requests!
