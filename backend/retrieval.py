import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_pinecone import PineconeVectorStore
load_dotenv()

embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

vector_store = PineconeVectorStore(
    index_name="langchainvector",
    embedding = embedding_model
)

# query = "How do I apply for work from home?"
# results = vector_store.similarity_search_with_score(
#     query=query,
#     k=5
# )

# for i, (result, score) in enumerate(results):
#     print(f"\nResult {i+1}")
#     print(f"\nScore: {score}")
#     print(f"\nContent:\n{result.page_content}")

#     source = os.path.basename(result.metadata["source"])
#     print(f"\nSource File: {source}")

def retrieve_documents(query, k=5):
    results = vector_store.similarity_search_with_score(
        query=query,
        k=k
    )
    return results