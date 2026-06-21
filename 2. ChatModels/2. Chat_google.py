from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemma-4-26b-a4b-it')

ans=model.invoke("What is the capital of India")

print(ans.content)