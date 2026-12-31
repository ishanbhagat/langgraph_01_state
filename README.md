# LangGraph Practice

This folder contains beginner and tool-enabled LangGraph examples. They
demonstrate typed state, nodes, edges, conditional routing, tool calls,
compiled graphs, graph invocation, and visualization.

## Files

- `state.py` - A command-line example with a typed state, two nodes, and a
  linear graph.
- `state.ipynb` - A notebook version that builds a simpler graph and explores
  LangGraph state and graph behavior.
- `assistant.py` - A Gemini-backed assistant graph with conditional routing
  between an assistant node and a tool node.
- `requirements.txt` - Standalone dependencies for this folder.
- `Dockerfile` - Container configuration that installs the requirements and
  runs `state.py`.
- `graph.png` - A generated Mermaid graph image from `state.py`.
- `graph1.png` - A generated graph image from the assistant example.

## Requirements

- Python 3.13 or newer
- `pip` or `uv`
- A Google API key for `assistant.py`

The folder has a standalone `requirements.txt`. From this folder, install
the dependencies with:

```bash
python -m pip install -r requirements.txt
```

The requirements contain `langgraph`, `grandalf`, `langchain-google-genai`,
`langchain-core`, and `dotenv`.

Alternatively, the workspace root has a `pyproject.toml` and `uv.lock`; you
can use `uv sync` from the workspace root instead.

## Run the Python Example

From the workspace root:

```bash
cd growtech/langgraph
python state.py
```

The script:

1. Defines a `State` with `name` and `greeting` fields.
2. Creates a `greeting_node` that builds a greeting for the supplied name.
3. Creates a `greet_rahul` node that replaces the greeting with one for Rahul.
4. Connects `START -> greeting -> greet_rahul -> END`.
5. Compiles and invokes the graph with `{"name": "Ishan"}`.
6. Prints the result and an ASCII graph.
7. Writes a Mermaid PNG to `graph.png`.

The final result has the greeting from the `greet_rahul` node because that node
runs after `greeting_node`.

## Run the Gemini Assistant

Create a `.env` file in this folder:

```dotenv
GOOGLE_API_KEY=your-google-api-key
```

Then run:

```bash
cd growtech/langgraph
python assistant.py
```

The assistant graph:

1. Loads `GOOGLE_API_KEY` from `.env`.
2. Initializes `ChatGoogleGenerativeAI` with `gemini-3.5-flash-lite`.
3. Defines an `add_numbers` tool.
4. Stores conversation messages in a typed `State`.
5. Routes from the assistant to the tool node when Gemini requests a tool.
6. Returns from the tool node to the assistant for a final response.
7. Ends when the assistant responds without a tool call.

The example asks: `What is 2 + 2? Use tools.` It prints each generated
message or tool call.

The `.env` file is ignored by the folder's `.gitignore` and must not be
committed.

## Open the Notebook

From the workspace root, with Jupyter installed by the workspace dependencies:

```bash
uv run jupyter notebook growtech/langgraph/state.ipynb
```

If you installed only this folder's `requirements.txt`, install Jupyter
separately with `python -m pip install jupyter`, then run
`python -m jupyter notebook state.ipynb` from this folder.

The notebook demonstrates a smaller graph that starts at `START`, runs a
`greeting_node`, and ends at `END`.

## Run with Docker

From this folder:

```bash
docker build -t langgraph-practice .
docker run --rm langgraph-practice
```

The Dockerfile uses Python 3.13 slim, installs `requirements.txt`, copies the
folder, and runs `state.py` by default.

To run `assistant.py` in the container, pass the API key and override the
command:

```bash
docker run --rm -e GOOGLE_API_KEY=your-google-api-key \
  langgraph-practice python assistant.py
```

## Key LangGraph Concepts

- `TypedDict` defines the shared state shape.
- `StateGraph(State)` creates a graph for that state.
- `add_node()` registers Python functions as graph nodes.
- `add_edge()` controls the execution order.
- `START` and `END` mark the entry and exit points.
- `compile()` creates an executable compiled graph.
- `invoke()` runs the graph with an initial state dictionary.
- `get_graph()` exposes the graph for ASCII or image visualization.
- `Annotated` with `add_messages` stores and updates conversation history.
- `ToolNode` executes tools requested by a model.
- `tools_condition` selects a tool route or the graph end.
- Conditional edges route execution based on the model's response.
