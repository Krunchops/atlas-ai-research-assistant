from sentence_transformers import CrossEncoder
reranker=CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)
def rerank_memories(query:str, memories:list[str],top_k:int=3):
    pairs=[[query,memory] for memory in memories]
    scores=reranker.predict(pairs)
    ranked=sorted(
        zip(memories,scores),
        key=lambda x:x[1],
        reverse=True
    )
    return [
        memory for memory, score in ranked[:top_k]
    ]