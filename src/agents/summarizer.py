import os
from dotenv import load_dotenv
from llama_index.core import GPTVectorStoreIndex,SimpleDirectoryReader ,Document
from llama_index.llms.openai import openai
from llama_index.core.settings import Settings

load_dotenv() 
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


class Summarizer:
    def __init__(self):
        Settings.llm = OpenAI


