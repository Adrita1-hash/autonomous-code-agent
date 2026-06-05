# Autonomous Multi-Agent Code Migration Framework

An enterprise-grade, multi-agent AI refactoring engine engineered to autonomously migrate legacy code into strict, modern Python 3 (PEP 8) production-grade syntax. Powered by a hybrid infrastructure using **LangGraph** for workflow orchestration, a local **ChromaDB Vector Store** for context-dependent rule retrieval, and **Llama 3.3 (via Groq)** for generative code optimization.

---

## 🏗️ System Architecture

The framework decouples orchestration flow from LLM prompting logic using a **Directed Cyclic Graph (DCG)** to implement autonomous verification and self-repair loops.

### Technical Workflow:
1. **RAG Extraction Node:** Conducts semantic similarity searches against a specialized local knowledge vector space using `all-MiniLM-L6-v2` embeddings to extract modern code rules.
2. **Generative Refactoring Node:** Consumes the legacy code source alongside the extracted RAG guidelines to formulate modernized, type-hinted alternatives via Llama 3.3.
3. **AST Quality Review Node:** Pipes generated strings directly into Python's native standard library compiler (`compile`). If an engine compilation `SyntaxError` exception is raised, the traceback log is caught and passed backward into the state channel to execute an immediate healing correction loop.

---

## 🛠️ Technology Stack

* **Orchestration Engine:** LangGraph (StateGraph runtime workflows)
* **Large Language Model:** Llama-3.3-70b-versatile via Groq Cloud API
* **Vector Database Engine:** ChromaDB
* **Local Text Embeddings:** HuggingFace (`sentence-transformers/all-MiniLM-L6-v2`)
* **Interface Layer:** Streamlit Web Application Framework

---

## 🚀 Getting Started

### 1. Prerequisites & Environment Setup
Clone the directory and activate an isolated python environment:
```bash
python -m venv venv
# On Windows
.\venv\Scripts\activate
# On Mac/Linux
source venv/bin/activate

2. Dependency Installation
Install required operational dependencies:
Bash
pip install streamlit langgraph langchain-groq langchain-huggingface sentence-transformers chromadb python-dotenv
3. Environment Variables Configuration
Create a .env file within the repository core root:

Code snippet
GROQ_API_KEY=your_actual_groq_api_key_here
4. Compiling the Knowledge Base Index
Populate documentation entries inside data/rules/python3_rules.txt and build the mathematical vectors database:

Bash
python src/database.py
5. Launching the Application
Execute the localized application host:
Bash
streamlit run app.py