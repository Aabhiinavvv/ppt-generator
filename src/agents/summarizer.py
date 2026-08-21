import os
from dotenv import load_dotenv

from llama_index.core import GPTVectorStoreIndex, Document
from llama_index.core.settings import Settings
from llama_index.llms.google_genai import GoogleGenAI
from llama_index.embeddings.google_genai import GoogleGenAIEmbedding


load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

class Summarizer:
    def __init__(self):
        Settings.llm = GoogleGenAI(
            model="gemini-2.5-flash",
            api_key=GEMINI_API_KEY
        )

        Settings.embed_model = GoogleGenAIEmbedding(
            model_name="gemini-embedding-2",
            api_key=GEMINI_API_KEY
        )

    def summarize_text(self, text):
        documents = [Document(text=text)]

        index = GPTVectorStoreIndex.from_documents(documents)

        query_engine = index.as_query_engine()

        response = query_engine.query(
            "Summarize this text into key points suitable for PowerPoint slides."
        )

        return response.response


if __name__ == "__main__":

    sample_text = """
    Artificial intelligence is changing how organizations operate.

    Businesses are adopting AI for automation, customer support,
    forecasting, and data-driven decision-making.

    Key Areas of AI Adoption:

    1. Automation — reduces repetitive manual work.
    2. Customer Service — improves response speed and personalization.
    3. Analytics — discovers trends and patterns in business data.
    4. Forecasting — supports planning and resource allocation.
    """

    summarizer = Summarizer()

    summary = summarizer.summarize_text(sample_text)

    print(summary)
