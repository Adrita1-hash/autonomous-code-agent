import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

try:
    # CHANGED TO THE ACTIVE PRODUCTION MODEL ID
    llm = ChatGroq(temperature=0, model_name="llama-3.3-70b-versatile")
    
    response = llm.invoke("Hello! Confirm that you can hear me.")
    print("\n✅ Connection Successful!")
    print(f"LLM Response: {response.content}\n")
except Exception as e:
    print("\n❌ Connection Failed. Check your API key or environment setup.")
    print(f"Error details: {e}\n")