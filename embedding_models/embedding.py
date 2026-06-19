from dotenv.main import load_dotenv
from langchain_openai import OpenAIEmbeddings

load_dotenv()
embeddings = OpenAIEmbeddings(model="text-embedding-3-large", dimensions=64)

texts = ["Hello this is Dhruv", "trying to figure life", "Going strong"]
vector = embeddings.embed_documents(texts)
print(vector)
