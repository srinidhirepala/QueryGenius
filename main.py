#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from utils import DocumentProcessor
from baseline_retriever import BaselineRetriever
from improved_retriever import ImprovedRetriever
from queries import QuerySet
from performance_tracker import PerformanceTracker
import json
import time

def main():
    print("=== QueryGenius System Comparison ===\n")
    
    # Initialize performance tracker
    tracker = PerformanceTracker()
    
    # Step 1: Load and process documents
    print("1. Loading and processing documents...")
    tracker.start_tracking("document_processing")
    processor = DocumentProcessor(chunk_size=512, chunk_overlap=50)
    
    # Check if data folder exists and has PDFs
    data_folder = "data"
    if not os.path.exists(data_folder) or not any(f.endswith('.pdf') for f in os.listdir(data_folder)):
        print(f"Error: No PDF files found in {data_folder} folder.")
        print("Please add PDF files to the data folder and run again.")
        return
    
    documents = processor.load_documents(data_folder)
    if not documents:
        print("No documents loaded. Exiting.")
        return
    
    chunks = processor.chunk_documents(documents)
    tracker.end_tracking("document_processing", {"chunks_processed": len(chunks), "documents_processed": len(documents)})
    
    # Step 2: Build baseline retriever
    print("\n2. Building baseline retriever...")
    baseline = BaselineRetriever()
    baseline.build_index(chunks)
    
    # Step 3: Build improved retriever
    print("\n3. Building improved retriever...")
    improved = ImprovedRetriever(baseline)
    
    # Step 4: Load test queries
    print("\n4. Loading test queries...")
    query_set = QuerySet()
    queries = query_set.get_all_queries()
    print(f"Loaded {len(queries)} test queries")
    
    # Step 5: Run comparison
    print("\n5. Running retrieval comparison...")
    tracker.start_tracking("query_processing")
    results = []
    
    total_baseline_time = 0
    total_improved_time = 0
    relevance_scores = []
    
    for i, query_data in enumerate(queries, 1):
        query = query_data['query']
        print(f"Processing query {i}/{len(queries)}: {query[:50]}...")
        
        # Get results from both systems
        start_time = time.time()
        baseline_results = baseline.retrieve(query, k=5)
        baseline_time = time.time() - start_time
        
        start_time = time.time()
        improved_results = improved.retrieve_and_rerank(query, final_k=5)
        improved_time = time.time() - start_time
        
        total_baseline_time += baseline_time
        total_improved_time += improved_time
        
        # Collect relevance scores
        if improved_results and improved_results[0].get('rerank_score'):
            relevance_scores.append(improved_results[0]['rerank_score'])
        
        # Store results
        result = {
            'query_id': query_data['id'],
            'query': query,
            'category': query_data['category'],
            'baseline_results': baseline_results,
            'improved_results': improved_results,
            'baseline_time': baseline_time,
            'improved_time': improved_time
        }
        
        results.append(result)
    
    tracker.end_tracking("query_processing", {
        "total_queries": len(queries),
        "avg_baseline_time": total_baseline_time / len(queries),
        "avg_improved_time": total_improved_time / len(queries),
        "avg_relevance_score": sum(relevance_scores) / len(relevance_scores) if relevance_scores else 0
    })
    
    # Step 6: Save results
    print("\n6. Saving results...")
    
    # Save performance metrics
    performance_summary = tracker.get_summary()
    with open('results/performance_metrics.json', 'w') as f:
        json.dump(performance_summary, f, indent=2)
    
    with open('results/comparison_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    # Step 7: Generate quick summary
    print("\n=== Quick Summary ===")
    print(f"Total queries processed: {len(results)}")
    
    # Calculate average scores for improved system
    avg_rerank_score = 0
    score_count = 0
    for result in results:
        for res in result['improved_results']:
            if 'rerank_score' in res:
                avg_rerank_score += res['rerank_score']
                score_count += 1
    
    if score_count > 0:
        avg_rerank_score /= score_count
        print(f"Average rerank score: {avg_rerank_score:.3f}")
    
    # Calculate source diversity
    baseline_sources = set()
    improved_sources = set()
    
    for result in results:
        for res in result['baseline_results']:
            baseline_sources.add(res['source'])
        for res in result['improved_results']:
            improved_sources.add(res['source'])
    
    print(f"Baseline unique sources: {len(baseline_sources)}")
    print(f"Improved unique sources: {len(improved_sources)}")
    
    print(f"\nResults saved to: results/comparison_results.json")
    print("Run evaluation.py to generate detailed analysis.")

if __name__ == "__main__":
    main()