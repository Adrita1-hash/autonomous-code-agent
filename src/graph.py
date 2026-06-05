from langgraph.graph import StateGraph, START, END
from src.state import AgentState
from src.nodes import (
    retrieve_rules_node,
    generate_code_node,
    reviewer_node,
    should_continue_edge
)

def create_migration_graph():
    # 1. Initialize the StateGraph with our custom AgentState schema
    workflow = StateGraph(AgentState)

    # 2. Register all our functional nodes into the graph architecture
    workflow.add_node("retrieve_rules", retrieve_rules_node)
    workflow.add_node("generate_code", generate_code_node)
    workflow.add_node("reviewer", reviewer_node)

    # 3. Set up the structural, linear edges
    # The system will ALWAYS go from START to rule retrieval, then straight to code generation
    workflow.add_edge(START, "retrieve_rules")
    workflow.add_edge("retrieve_rules", "generate_code")
    workflow.add_edge("generate_code", "reviewer")

    # 4. Add the Conditional Edge (The Loop Mechanism)
    # After the reviewer node finishes, it calls 'should_continue_edge' to decide what path to take
    workflow.add_conditional_edges(
        "reviewer",
        should_continue_edge,
        {
            "fix_code": "generate_code",  # If edge returns 'fix_code', loop back to generator
            "exit_graph": END              # If edge returns 'exit_graph', stop execution
        }
    )

    # 5. Compile the structural workflow configuration into an executable runtime app
    app = workflow.compile()
    return app

# Expose a ready-to-run instance of the agent system
migration_agent = create_migration_graph()