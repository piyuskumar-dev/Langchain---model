from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv

load_dotenv()

model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# text="Delhi is the capital of India"

# vector = model.embed_query(text)

# print(str(vector))

# FOR DOCUMENTS 
document=[
    "Delhi is the Caiptal of India",
    "Paris is the Caiptal of France",
    "Mumbai is the Financial Capital of India"
]

vector = model.embed_documents(document)
print(str(vector))