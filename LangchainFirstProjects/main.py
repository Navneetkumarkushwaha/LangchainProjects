from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

#Initialize Gemini Flash 2.5
llm = ChatGoogleGenerativeAI(
    model = "gemini-3.5-flash-lite",
    temperature=0.7
)

response = llm.invoke("How is the weather in Rome?")
print(response.text)