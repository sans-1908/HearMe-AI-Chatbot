from dotenv import load_dotenv
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
from llama_index.llms.openai import OpenAI as LlamaOpenaAI

load_dotenv()

llama_llm=LlamaOpenaAI(
    model="gpt-3.5-turbo"
)

documents= SimpleDirectoryReader("data").load_data() #reads all support doc types in data folder -> converts structured format for indexing

index = VectorStoreIndex.from_documents(documents) #converts into vector embeddings

query_engine= index.as_query_engine(llm=llama_llm) #transforms veector into query engine


def query_documents(user_query:str)-> str:
    return str(query_engine.query(user_query))

