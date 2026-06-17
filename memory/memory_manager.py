import chromadb
from memory.reranker import rerank_memories
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction
client=chromadb.PersistentClient(path="atlas_memory")
embedding_function=SentenceTransformerEmbeddingFunction("all-MiniLM-L6-v2")
collection=client.get_or_create_collection(name="research_memory",embedding_function=embedding_function)
def store_memory(text:str,metadata:dict | None=None): #storing the memory so we can retrieve it again
    memory_id=str(collection.count()+1)
    print("\nMEMORY COUNT:")
    print(collection.count())
    collection.add(ids=[memory_id],documents=[text], metadatas=metadata or {})

def retreive_memory(query:str, k:int=10):
    results=collection.query(
        query_texts=[query],n_results=k
    )
    memories=results["documents"][0]
    reranked_memories=(rerank_memories(query=query,memories=memories,top_k=k))
    return reranked_memories