from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-flash-latest",
    temperature=0.3, #control randomness of output (0 to 2)
    max_output_tokens=1024 #it stops generating after certain limit token exceeded
)
result = llm.invoke("give a short name for a github repo that conatains this code where  i am learing to work with langchain")
print(result.content)