from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen3-8B",
    task="text-generation"
)

model=ChatHuggingFace(llm=llm)

ans = model.invoke("What is the capital of India")

print(ans.content)