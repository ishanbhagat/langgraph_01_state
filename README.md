# LangGraph Practice

This folder contains beginner LangGraph examples that demonstrate how to
define state, add nodes, connect them with edges, compile a graph, invoke it,
and visualize the resulting workflow.

## Files

- `state.py` - A command-line example with a typed state, two nodes, and a
  linear graph.
- `state.ipynb` - A notebook version that builds a simpler graph and explores
  LangGraph state and graph behavior.
- `graph.png` - A generated Mermaid graph image from the Python example.

## Requirements

- Python 3.13 or newer
- `uv`
- The workspace dependencies from the project root `pyproject.toml`

From the workspace root, install the dependencies with:

```bash
uv sync
```

## Run the Python Example

From the workspace root:

```bash
cd growtech/langgraph
uv run python state.py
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

## Open the Notebook

From the workspace root:

```bash
uv run jupyter notebook growtech/langgraph/state.ipynb
```

The notebook demonstrates a smaller graph that starts at `START`, runs a
`greeting_node`, and ends at `END`.

## Key LangGraph Concepts

- `TypedDict` defines the shared state shape.
- `StateGraph(State)` creates a graph for that state.
- `add_node()` registers Python functions as graph nodes.
- `add_edge()` controls the execution order.
- `START` and `END` mark the entry and exit points.
- `compile()` creates an executable compiled graph.
- `invoke()` runs the graph with an initial state dictionary.
- `get_graph()` exposes the graph for ASCII or image visualization.
