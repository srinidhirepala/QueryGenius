# Project Overview

## Objective
Demonstrate measurable improvement in document retrieval quality using AI-powered re-ranking techniques.

## Architecture

### Components
- **Document Processor** (`src/utils.py`): PDF loading and chunking
- **Baseline Retriever** (`src/baseline_retriever.py`): Standard semantic search
- **Improved Retriever** (`src/improved_retriever.py`): Two-stage retrieval with re-ranking
- **Evaluation Framework** (`src/evaluation.py`): Statistical analysis and reporting
- **Performance Tracker** (`src/performance_tracker.py`): Metrics collection

### Data Flow
1. **Load Documents** → PDF papers from `data/` folder
2. **Process & Chunk** → 512-token chunks with 50-token overlap
3. **Build Indexes** → FAISS vector store for both systems
4. **Run Queries** → 17 test queries across 4 categories
5. **Compare Results** → Statistical analysis of improvements
6. **Generate Reports** → Comprehensive evaluation documentation

## Key Metrics
- **Relevance Scores**: Cross-encoder confidence ratings
- **Source Diversity**: Unique documents in results
- **Processing Speed**: Query response times
- **Memory Usage**: System resource consumption

## Success Criteria
-  65% improvement in relevance scores
-  Statistical significance (p < 0.05)
-  Production-ready API interface
- Comprehensive evaluation framework