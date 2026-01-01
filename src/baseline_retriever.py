from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from typing import List, Dict
import os

class BaselineRetriever:
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.embeddings = HuggingFaceEmbeddings(
            model_name=model_name,
            model_kwargs={'device': 'cpu'}
        )
        self.vectorstore = None
        self.retriever = None
    
    def build_index(self, chunks):
        """Build FAISS index from document chunks"""
        print(f"Building index from {len(chunks)} chunks...")
        
        self.vectorstore = FAISS.from_documents(chunks, self.embeddings)
        self.retriever = self.vectorstore.as_retriever(
            search_type="similarity",
            search_kwargs={"k": 5}
        )
        
        print("Baseline index built successfully!")
    
    def retrieve(self, query: str, k: int = 5) -> List[Dict]:
        """Retrieve relevant chunks for a query"""
        if not self.retriever:
            raise ValueError("Index not built. Call build_index() first.")
        
        docs = self.retriever.invoke(query)
        
        results = []
        for i, doc in enumerate(docs[:k]):
            results.append({
                'rank': i + 1,
                'content': doc.page_content,
                'source': doc.metadata.get('source_file', 'unknown'),
                'page': doc.metadata.get('page', 'unknown')
            })
        
        return results
    
    def save_index(self, path="baseline_index"):
        """Save FAISS index to disk"""
        if self.vectorstore:
            self.vectorstore.save_local(path)
            print(f"Index saved to {path}")
    
    def load_index(self, path="baseline_index"):
        """Load FAISS index from disk"""
        if os.path.exists(path):
            self.vectorstore = FAISS.load_local(path, self.embeddings)
            self.retriever = self.vectorstore.as_retriever(
                search_type="similarity",
                search_kwargs={"k": 5}
            )
            print(f"Index loaded from {path}")
        else:
            print(f"Index path {path} not found")