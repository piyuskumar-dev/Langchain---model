from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model= ChatOpenAI(model='gpt-4')

ans = model.invoke("What is the Captial of India")

print(ans)