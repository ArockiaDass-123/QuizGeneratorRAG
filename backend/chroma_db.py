import json
import os
from langchain_community.embeddings.sentence_transformer import SentenceTransformerEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
from config import config

# Initialize embeddings
embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")

def get_chroma_client():
    """Returns the ChromaDB vector store instance."""
    return Chroma(
        collection_name="sports_knowledge",
        embedding_function=embeddings,
        persist_directory=config.CHROMA_DB_DIR
    )

def initialize_database():
    """Loads sample data into ChromaDB if it doesn't already exist."""
    if os.path.exists(config.CHROMA_DB_DIR) and os.listdir(config.CHROMA_DB_DIR):
        print("ChromaDB already initialized.")
        return
        
    print("Initializing ChromaDB with sample data...")
    if not os.path.exists(config.DATA_PATH):
        print(f"Error: Sample data not found at {config.DATA_PATH}")
        return

    with open(config.DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    documents = []
    for item in data:
        doc = Document(
            page_content=item["text"],
            metadata={"sport": item["sport"]}
        )
        documents.append(doc)

    vectorstore = get_chroma_client()
    vectorstore.add_documents(documents)
    print(f"Successfully added {len(documents)} documents to ChromaDB.")

def retrieve_context(sport: str, k: int = 5):
    """Retrieves the top-k most relevant documents for a given sport."""
    vectorstore = get_chroma_client()
    # Filter by sport in metadata to narrow search space
    docs = vectorstore.similarity_search(
        f"facts and trivia about {sport}", 
        k=k,
        filter={"sport": sport}
    )
    return [doc.page_content for doc in docs]

if __name__ == "__main__":
    initialize_database()
