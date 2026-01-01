from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
import re
from typing import List

class DocumentProcessor:
    def __init__(self, chunk_size=512, chunk_overlap=50):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", " ", ""]
        )
    
    def load_documents(self, data_folder="data"):
        """Load all PDF documents from folder"""
        documents = []
        for filename in os.listdir(data_folder):
            if filename.endswith('.pdf'):
                try:
                    loader = PyPDFLoader(os.path.join(data_folder, filename))
                    docs = loader.load()
                    for doc in docs:
                        doc.metadata['source_file'] = filename
                    documents.extend(docs)
                    print(f"Loaded: {filename}")
                except Exception as e:
                    print(f"Error loading {filename}: {e}")
        return documents
    
    def clean_text(self, text):
        """Clean extracted text"""
        text = re.sub(r'\s+', ' ', text)
        text = re.sub(r'[^\w\s.,!?;:()\-]', '', text)
        return text.strip()
    
    def chunk_documents(self, documents):
        """Split documents into chunks"""
        chunks = []
        for doc in documents:
            cleaned_text = self.clean_text(doc.page_content)
            doc.page_content = cleaned_text
            doc_chunks = self.text_splitter.split_documents([doc])
            chunks.extend(doc_chunks)
        print(f"Created {len(chunks)} chunks from {len(documents)} documents")
        return chunks