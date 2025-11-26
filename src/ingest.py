import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient


load_dotenv()


def ingest_document(pdf_path):
    print(f"Loading {pdf_path}...")

    loader = PyPDFLoader(pdf_path)
    docs = loader.load()

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    splits = text_splitter.split_documents(docs)
    print(f"Split into {len(splits)} chunks.")


    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small",
        base_url=os.getenv("OPENAI_BASE_URL"),
        api_key=os.getenv("OPENAI_API_KEY")
    )

    url = os.getenv("QDRANT_URL")
    collection_name = os.getenv("COLLECTION_NAME")

    print("Indexing to Qdrant...")
    QdrantVectorStore.from_documents(
        splits,
        embeddings,
        url=url,
        collection_name=collection_name,
        force_recreate=True
    )
    print("Ingestion Complete!")

if __name__ == "__main__":

    ingest_document("src/Ryanair-2024-Annual-Report.pdf")