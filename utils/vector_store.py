from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)

vector_store = None


def create_vector_store(chunks):

    global vector_store

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    print("\n========== VECTOR DB ==========")
    print(f"Vector DB Created")
    print(f"Total Chunks: {len(chunks)}")
    print("===============================\n")

    return vector_store


def get_vector_store():
    return vector_store