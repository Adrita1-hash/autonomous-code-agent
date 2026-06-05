import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_groq import ChatGroq
from src.state import AgentState

load_dotenv()

# Setup paths and models
DB_DIR = os.path.join(os.getcwd(), "vector_db")
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
# Reconnect to our existing local vector database
db = Chroma(persist_directory=DB_DIR, embedding_function=embeddings)

# Initialize our LLM engine
llm = ChatGroq(temperature=0, model_name="llama-3.3-70b-versatile")


def retrieve_rules_node(state: AgentState) -> dict:
    """
    Node 1: Looks up relevant Python 3 migration standards in ChromaDB
    based on the legacy code provided by the user.
    """
    print("\n🔍 Node 1: Fetching modern Python rules from Vector DB...")
    legacy_code = state["original_code"]
    
    # Semantic search query matching the intent of the old code
    docs = db.similarity_search(legacy_code, k=2)
    retrieved_context = "\n".join([doc.page_content for doc in docs])
    
    # Return updates to the state
    return {"retrieved_docs": retrieved_context}


def generate_code_node(state: AgentState) -> dict:
    """
    Node 2: Takes the legacy code and retrieved rules, then 
    generates optimized, type-hinted Python 3 code.
    """
    print("\n💻 Node 2: Refactoring code into modern Python 3...")
    
    system_prompt = (
        "You are an elite automated Python refactoring expert. Your job is to upgrade legacy Python code "
        "into strict Python 3 syntax. You must apply standard Type Hinting, use modern built-in utilities, "
        "and enforce clean PEP 8 coding standards based on the retrieved documentation rules provided.\n\n"
        f"Retrieved Guidelines:\n{state['retrieved_docs']}\n\n"
        "CRITICAL INSTRUCTION: Respond ONLY with the clean rewritten Python code wrapped in standard triple backticks "
        "```python ... ```. Do not add conversational intro text or notes outside the markdown block."
    )
    
    user_prompt = f"Refactor this legacy code block:\n\n{state['original_code']}"
    
    # If the Reviewer Node found errors previously, append them to the prompt to force correction
    if state.get("error_logs"):
        user_prompt += f"\n\n⚠️ CRITICAL FIX REQUIRED: Your previous attempt had errors:\n{state['error_logs']}\nPlease correct these specific issues."

    # Invoke the LLM
    response = llm.invoke([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ])
    
    # Update state with the newly rewritten code and increment loop tracker
    current_count = state.get("iteration_count", 0) + 1
    return {
        "current_code": response.content.strip(),
        "iteration_count": current_count
    }

import ast

def reviewer_node(state: AgentState) -> dict:
    """
    Node 3: Programmatically checks the generated code for syntax errors.
    If bugs are found, logs the exact error message to loop back.
    """
    print("\n🧪 Node 3: Running Static Analysis Quality Review...")
    generated_output = state["current_code"]
    
    # Extract the raw code out of the markdown blocks (```python ... ```)
    raw_code = generated_output
    if "```python" in generated_output:
        raw_code = generated_output.split("```python")[1].split("```")[0].strip()
    elif "```" in generated_output:
        raw_code = generated_output.split("```")[1].split("```")[0].strip()

    try:
        # Programmatically compile the code to check for real syntax errors
        # This acts like a mini compiler compiler verification step
        compile(raw_code, filename="<agent_code>", mode="exec")
        
        print("🎉 Review Passed! No syntax errors detected.")
        return {"error_logs": None}  # Clear any previous errors on success
        
    except SyntaxError as e:
        # Capture the exact line number and error description thrown by Python
        error_msg = f"SyntaxError: {e.msg} on Line {e.lineno}"
        print(f"❌ Review Failed! Found structural bug: {error_msg}")
        return {"error_logs": error_msg}


def should_continue_edge(state: AgentState) -> str:
    """
    Conditional Routing Edge: Determines whether to route the state back
    to the coder for fixing, or exit the graph.
    """
    # Case 1: If there's an error and we haven't looped too many times, go fix it
    if state.get("error_logs") and state.get("iteration_count", 0) < 3:
        print(f"🔄 Routing Condition: Sending code back to Node 2 for repairs (Attempt {state['iteration_count']}/3)")
        return "fix_code"
        
    # Case 2: Max iterations reached, stop to prevent infinite billing loops
    elif state.get("error_logs") and state.get("iteration_count", 0) >= 3:
        print("🛑 Routing Condition: Maximum repair attempts reached. Exiting with known logs.")
        return "exit_graph"
        
    # Case 3: Code is perfectly clean!
    else:
        print("🚀 Routing Condition: Code is flawless. Proceeding to exit!")
        return "exit_graph"