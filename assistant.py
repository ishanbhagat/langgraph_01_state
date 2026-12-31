
import os

# from pprint import pprint
from typing import Annotated, TypedDict

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage

# from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition

# Load environment variables from the .env file
load_dotenv()

# Retrieve the Google API key from environment variables
GOOGLE_API = os.getenv("GOOGLE_API_KEY")

# Check whether the API key is available
if not GOOGLE_API:
    raise ValueError("No API key found.")

# Initialize the Gemini chat model
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

# Define a tool function that adds two numbers
def add_numbers(a: int, b: int):
    """Add two numbers and return their sum."""
    return int(a) + int(b)

# Create a list containing the tools available to the model
tools = [add_numbers]

# Bind the tool definitions to the model so it can request tool calls
model_with_tool = model.bind_tools(tools)

# Define the graph state.
# The messages field stores the conversation history.
# add_messages appends new messages and handles message updates.
class State(TypedDict):
    messages: Annotated[list, add_messages]

# Define the assistant node.
# It sends the current conversation to the model
# and returns the model's response to the graph state.
def assistant(state: State):
    response = model_with_tool.invoke(state["messages"])
    return {"messages": response}

# Create a prebuilt tool node to execute the requested tools
tool_node = ToolNode(tools)

# Initialize the StateGraph using the State schema
builder = StateGraph(State)

# Register the assistant and tools nodes in the graph
builder.add_node("assistant", assistant)
builder.add_node("tools", tool_node)

# Define the starting edge: begin execution at the assistant node
builder.add_edge(START, "assistant")

# Add conditional routing after the assistant node:
# - If the model requests a tool call, route to the tools node.
# - If the model does not request a tool call, end graph execution.
builder.add_conditional_edges(
    "assistant",
    tools_condition,
    {
        "tools": "tools",
        END: END
    }
)

# After tool execution, return to the assistant node
# so the model can process the tool results and respond.
builder.add_edge("tools", "assistant")

# Compile the graph into an executable workflow
graph = builder.compile()

# Visualize the graph structure (optional)
# print(graph.get_graph().draw_ascii())
# graph.get_graph().draw_mermaid_png(output_file_path="graph1.png")

# Invoke the graph with an initial user message
result = graph.invoke({
    "messages": [
        HumanMessage(content="What is 2 + 2? Use tools.")
    ]
})

# Display all messages generated during graph execution
for message in result["messages"]:
    print(f"{type(message).__name__}\t : {message.text if message.content else message.tool_calls}")
