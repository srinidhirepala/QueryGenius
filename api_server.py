#!/usr/bin/env python3

from flask import Flask, request, jsonify, render_template_string
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from baseline_retriever import BaselineRetriever
from improved_retriever import ImprovedRetriever
from utils import DocumentProcessor

app = Flask(__name__)

# Global retrievers (loaded once)
baseline_retriever = None
improved_retriever = None

def initialize_system():
    """Initialize the RAG system"""
    global baseline_retriever, improved_retriever
    
    print("Initializing RAG system...")
    
    # Load and process documents
    processor = DocumentProcessor()
    documents = processor.load_documents("data")
    chunks = processor.chunk_documents(documents)
    
    # Build retrievers
    baseline_retriever = BaselineRetriever()
    baseline_retriever.build_index(chunks)
    
    improved_retriever = ImprovedRetriever(baseline_retriever)
    
    print("RAG system initialized successfully!")

@app.route('/')
def home():
    """Simple web interface"""
    return render_template_string('''
    <!DOCTYPE html>
    <html>
    <head>
        <title>RAG Retrieval System</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            .container { max-width: 800px; margin: 0 auto; }
            .result { border: 1px solid #ddd; padding: 15px; margin: 10px 0; border-radius: 5px; }
            .baseline { background-color: #f9f9f9; }
            .improved { background-color: #e8f5e8; }
            input[type="text"] { width: 100%; padding: 10px; margin: 10px 0; }
            button { padding: 10px 20px; background: #007cba; color: white; border: none; border-radius: 5px; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🔍 RAG Retrieval System Demo</h1>
            <p>Compare baseline vs improved retrieval systems</p>
            
            <form id="searchForm">
                <input type="text" id="query" placeholder="Enter your question about LLMs..." required>
                <button type="submit">Search</button>
            </form>
            
            <div id="results"></div>
        </div>
        
        <script>
        document.getElementById('searchForm').onsubmit = async function(e) {
            e.preventDefault();
            const query = document.getElementById('query').value;
            
            const response = await fetch('/api/search', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({query: query})
            });
            
            const data = await response.json();
            
            let html = '<h3>Results for: "' + query + '"</h3>';
            
            html += '<h4>Baseline System:</h4>';
            data.baseline.forEach((result, i) => {
                html += `<div class="result baseline">
                    <strong>Rank ${i+1}:</strong> ${result.content.substring(0, 200)}...
                    <br><small>Source: ${result.source}</small>
                </div>`;
            });
            
            html += '<h4>Improved System:</h4>';
            data.improved.forEach((result, i) => {
                html += `<div class="result improved">
                    <strong>Rank ${i+1} (Score: ${result.rerank_score.toFixed(3)}):</strong> ${result.content.substring(0, 200)}...
                    <br><small>Source: ${result.source}</small>
                </div>`;
            });
            
            document.getElementById('results').innerHTML = html;
        };
        </script>
    </body>
    </html>
    ''')

@app.route('/api/search', methods=['POST'])
def search_api():
    """API endpoint for retrieval"""
    try:
        data = request.get_json()
        query = data.get('query', '')
        
        if not query:
            return jsonify({'error': 'Query is required'}), 400
        
        # Get results from both systems
        baseline_results = baseline_retriever.retrieve(query, k=3)
        improved_results = improved_retriever.retrieve_and_rerank(query, final_k=3)
        
        return jsonify({
            'query': query,
            'baseline': baseline_results,
            'improved': improved_results,
            'status': 'success'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'system': 'RAG Retrieval System',
        'version': '1.0.0'
    })

if __name__ == '__main__':
    initialize_system()
    print("\n🚀 RAG API Server starting...")
    print("📱 Web Interface: http://localhost:5000")
    print("🔗 API Endpoint: http://localhost:5000/api/search")
    app.run(debug=True, host='0.0.0.0', port=5000)