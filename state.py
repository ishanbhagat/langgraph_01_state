
from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class State(TypedDict):
    name: str
    greeting: str

def greeting_node(state: State):
    name = state["name"]
    greeting = f"Hello {name}, how can i help you?"
    return {"greeting": greeting}

def greet_rahul(state:State):
    name = "Rahul"
    greeting = f"Hello {name}."
    return {"greeting": greeting}

builder = StateGraph(State)
builder.add_node("greeting", greeting_node)
builder.add_node("greet_rahul", greet_rahul)
builder.add_edge(START, "greeting")
builder.add_edge("greeting", "greet_rahul")
builder.add_edge("greet_rahul", END)
graph = builder.compile()

result = graph.invoke({"name": "Ishan"})
print(result)

print(graph.get_graph().draw_ascii())
print("Graph in byte formate generated: ", graph.get_graph().draw_mermaid_png(output_file_path="graph.png"))


