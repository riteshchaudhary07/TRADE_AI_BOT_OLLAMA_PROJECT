
from langchain_ollama import OllamaLLM

def load_llm():

    llm = OllamaLLM(
        model="phi3"
    )

    return llm

