from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

model = OpenAI(model='gpt-3.5-turbo-instruct')

ans = model.invoke("What is the captial of India")

print(ans)