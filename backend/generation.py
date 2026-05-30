from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from retrieval import retrieve_documents
load_dotenv()

# query = "How do I apply for work from home?"
# query = input("Ask your question: ")
# results = retrieve_documents(query)

llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0
)

def generate_answer(query):
    results = retrieve_documents(query)
    context = "\n\n".join([result.page_content for result, score in results])

    prompt = f"""You are an AI assistant for an IT company. Answer ONLY from the provided context. If the information is unavailable, say:
    'I could not find that information in the company documents.'
    Context:
    {context}
    Question:
    {query}
    """

    response = llm.invoke(prompt)
    return response.content