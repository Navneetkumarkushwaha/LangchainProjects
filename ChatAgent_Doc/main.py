from pathlib import Path
from dotenv import load_dotenv
from langchain_core.messages import content, HumanMessage,SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from pypdf import PdfReader

# Load the API key
load_dotenv()
# Documents and system prompt
directory = Path('My Documents')

# Iterate over each file
def load_documens(directory = 'My Documents'):
    documents = []
    for file_path in Path(directory).rglob('*'):
        if file_path.suffix in {'.txt','.pdf','.md'}:
            if file_path.suffix == '.pdf':
                reader = PdfReader(str(file_path))
                content = "\n".join(page.extract_text() for page in reader.pages)
            else:
                content = file_path.read_text()
            documents.append({
                'path': str(file_path.relative_to(directory)),
                'content': content
            })
    return documents
def create_context(document_list):
    context = ''
    for doc in document_list:
        context = context + f'_________{doc['path']}_____\n{doc['content']}\n\n'
    return context
context = create_context(load_documens())

big_string = "Rabit company revenue in 2025 was 42000"
system_prompt = f"""You are helful assistant that answer questions about these:{context} """

#Set up message for the LLM
messages =[
    SystemMessage(content=system_prompt)
]

#Append the user query to messages
user_query = input('Enter your query: ')
messages.append(HumanMessage(content=user_query))

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

response = llm.invoke(messages)

print(response.content[0]['text'])