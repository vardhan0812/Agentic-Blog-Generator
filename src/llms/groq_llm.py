from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

class GroqLLM:
    def __init__(self):
        load_dotenv()
        self.groq_api_key = os.getenv("GROQ_API_KEY")

    def get_llm(self):
        if not self.groq_api_key:
            raise ValueError("GROQ_API_KEY is not set")

        llm = ChatGroq(
            model="llama-3.1-8b-instant",
        )
        return llm


    
    

