import os
from dotenv import load_dotenv
from llama_index.core import GPTVectorStoreIndex,SimpleDirectoryReader ,Document
from llama_index.llms.openai import openai
from llama_index.core.settings import Settings

load_dotenv() 
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


class Summarizer:
    def __init__(self):
        Settings.llm = OpenAI(model="GPT-4o",api_key = OPENAI_API_KEY)

    def summarize_text():
        documents = [Document(text=text)]
        index = GPTVectorStoreIndex.from_docments(documents)
        query_engine = index.as_query_engine()

        response = query_engine.query("summarize this text into key points sutiable for powerpoint slides.")
        return response.response

    

        
