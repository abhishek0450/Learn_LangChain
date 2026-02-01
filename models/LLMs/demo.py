from langchain_google_genai import GoogleGenerativeAI 
from dotenv import load_dotenv

load_dotenv()

# Use GoogleGenerativeAI
llm = GoogleGenerativeAI(
    model="gemini-flash-latest",
    temperature=0.3
)

# strictly string in -> string out
result = llm.invoke("What is the capital of Delhi?")

print(result)