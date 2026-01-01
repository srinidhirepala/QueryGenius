from sentence_transformers import CrossEncoder
from typing import List, Dict
import numpy as np

class ImprovedRetriever:
    def __init__(self, base_retriever, reranker_model="cross-encoder/ms-marco-MiniLM-L-6-v2"):
        self.base_retriever = base_retriever
        self.cross_encoder = CrossEncoder(reranker_model)
        
    def retrieve_and_rerank(self, query: str, initial_k: int = 20, final_k: int = 5) -> List[Dict]:
        """Two-stage retrieval: initial retrieval + cross-encoder reranking"""
        
        # Stage 1: Initial retrieval (get more candidates)
        initial_results = self.base_retriever.retrieve(query, k=initial_k)
        
        if not initial_results:
            return []
        
        # Stage 2: Re-ranking with cross-encoder
        query_doc_pairs = [(query, result['content']) for result in initial_results]
        
        # Get relevance scores
        scores = self.cross_encoder.predict(query_doc_pairs)
        
        # Combine results with scores
        for i, result in enumerate(initial_results):
            result['rerank_score'] = float(scores[i])
        
        # Sort by rerank score (descending)
        reranked_results = sorted(initial_results, key=lambda x: x['rerank_score'], reverse=True)
        
        # Update ranks and return top k
        final_results = []
        for i, result in enumerate(reranked_results[:final_k]):
            result['rank'] = i + 1
            final_results.append(result)
        
        return final_results
    
    def retrieve(self, query: str, k: int = 5) -> List[Dict]:
        """Wrapper method for compatibility"""
        return self.retrieve_and_rerank(query, final_k=k)