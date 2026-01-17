from typing import TypedDict
import string
import random
# Define ChainState, a custom state object.
# States are always TypedDicts.

class ChainState(TypedDict):
    n: int
    letter: str

initial_state = ChainState(n=1, letter='a')

# define a langgraph node.
# all nodes are functions that take a state object and return a state object.
# this node modifies the state by adding a random letter to the state.

def add(state: ChainState) -> ChainState:
    random_letter = random.choice(string.ascii_letters)
    return {**state, 'n': state['n'] + 1, 'letter': random_letter}

# Define another langgraph node.
# this function only reads the state object.
def print_out(state: ChainState) -> ChainState:
    print(f'Current n: {state["n"]}, Letter: {state["letter"]}')
    return state

# now initialise the langgraph workflow.
# this is a StateGraph initialised with our state class.
from langgraph.graph import StateGraph

workflow = StateGraph(ChainState)

# add each function as nodes.
# NOTE: node name and function name may be different.
workflow.add_node("add_node", add)
workflow.add_node("print_node", print_out)

# create a transition between the add and print nodes.
workflow.add_edge('add_node','print_node')

# create a stop condition.
# this is an alternate stop condition
# which returns the next node as a return value.

def should_continue(state: ChainState):
    if state['n'] >= 13:
        return END
    else:
        return 'add_node'

# add conditional edge to the workflow.
# should_continue will return the next node to execute.
from langgraph.constants import END
workflow.add_conditional_edges("print_node", should_continue)

# start workflow at 'add' node.
workflow.set_entry_point("add_node")

# compile and run workflow.
app = workflow.compile()
app.invoke({'n': 1, 'letter': ''})
