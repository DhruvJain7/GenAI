import os

from dotenv import load_dotenv
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

# This searches for your .env file and loads the variables into os.environ
load_dotenv()
token = os.environ.get("HUGGINGFACEHUB_API_TOKEN")
print(f"Token loaded: {str(token)[:5]}... (Length: {len(str(token))})")
repo_id = "deepseek-ai/DeepSeek-R1"

llm = HuggingFaceEndpoint(
    repo_id=repo_id,
    task="text-generation",
    provider="auto",
)

model = ChatHuggingFace(llm=llm, model_id=repo_id)
response = model.invoke("Who are you?")
print(response.content)
