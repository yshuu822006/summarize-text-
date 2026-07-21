import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

try:
    llm = ChatGroq(model="Gemma-7b-It", groq_api_key=api_key)
    print("Initialization successful")
    # try a quick invoke
    response = llm.invoke("Hello")
    print("Response:", response)
except Exception as e:
    import traceback
    traceback.print_exc()
