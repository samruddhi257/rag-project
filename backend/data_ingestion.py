import os

# from langchain_community.document_loaders import PyPDFLoader
# from langchain_community.document_loaders import Docx2txtLoader
from langchain_docling.loader import DoclingLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from pinecone import Pinecone, ServerlessSpec
from langchain_pinecone import PineconeVectorStore 
from langchain_docling.loader import ExportType
load_dotenv()

#DATA LOADING
documents_path = "data"

def load_documents(folder_path):
    all_documents = []

    supported_extensions = [".pdf", ".docx"]
    for file in os.listdir(folder_path):
        if not any(file.endswith(ext) for ext in supported_extensions):
            continue
        file_path = os.path.join(folder_path, file)

        # # PDFs
        # if file.endswith(".pdf"):
        #     loader = PyPDFLoader(file_path)
        #     document = loader.load()
        #     all_documents.extend(document)

        # # Docx
        # elif file.endswith(".docx"):
        #     loader = Docx2txtLoader(file_path)
        #     document = loader.load()
        #     all_documents.extend(document)

        loader = DoclingLoader(
            file_path=file_path,
            export_type=ExportType.MARKDOWN
        )
        document = loader.load()
        all_documents.extend(document)
    print(f"\nTotal documents loaded: {len(all_documents)}")
    return all_documents

docs = load_documents(documents_path)

#CHUNKING
def split_documents(documents, chunk_size=1000, chunk_overlap=200):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size = chunk_size,
        chunk_overlap = chunk_overlap,
        separators=["\n\n", "\n", " ",""]
    )

    split_docs = text_splitter.split_documents(documents)
    print(f"Split {len(documents)} into {len(split_docs)} chunks")

    # if split_docs:
    #     print("\nExample chunk:")
    #     print(f"Chunk 1: {split_docs[0].page_content}")
    #     print(f"Chunk 2: {split_docs[1].page_content}")
    #     print(f"Metadata 1: {split_docs[0].metadata}")

    return split_docs

chunks = split_documents(docs)

#EMBEDDINGS
def create_embeddings():
    embedding_model = OpenAIEmbeddings(
        model="text-embedding-3-small"
    )
    # sample_vector = embedding_model.embed_query(chunks[0].page_content)
    # print(f"\nVector Length: {len(sample_vector)}")
    # print(f"\nFirst 10 Values:\n{sample_vector[:10]}")
    return embedding_model

embeddings = create_embeddings()

#VECTOR STORE

def connect_pinecone():

    pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))

    index_name = "langchainvector"
    if index_name not in pc.list_indexes().names():

        pc.create_index(
            name=index_name,
            dimension=1536,
            metric="cosine",
            spec=ServerlessSpec(
                cloud="aws",
                region="us-east-1"
            )
        )

    return index_name

def upsert_vector_data(chunks, embeddings, index_name):
    vector_store = PineconeVectorStore.from_documents(
    documents=chunks,
    embedding=embeddings,
    index_name=index_name
    )
    print(f"\nStored {len(chunks)} chunks in Pinecone")
    return vector_store

index_name = connect_pinecone()
vector_store = upsert_vector_data(chunks, embeddings, index_name)


    
