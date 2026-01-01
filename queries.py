class QuerySet:
    def __init__(self):
        self.queries = {
            "factual": [
                "What are the key components of the Transformer architecture?",
                "How does BERT differ from GPT in terms of training objectives?",
                "What is the computational complexity of self-attention mechanisms?",
                "What are the main advantages of using positional encodings?",
                "How does instruction tuning improve model alignment?"
            ],
            
            "comparative": [
                "Compare the performance of BERT and RoBERTa on GLUE benchmarks",
                "What are the differences between encoder-only and decoder-only models?",
                "How do different attention patterns affect model performance?",
                "Compare constitutional AI with RLHF approaches"
            ],
            
            "technical": [
                "What optimization techniques are used for training large language models?",
                "How does gradient accumulation help in training with limited memory?",
                "What are the scaling laws for language model performance?",
                "How does mixture of experts architecture work in large models?"
            ],
            
            "application": [
                "How can retrieval-augmented generation improve factual accuracy?",
                "What are the best practices for few-shot prompting?",
                "How do chain-of-thought prompts enhance reasoning capabilities?",
                "What evaluation metrics are most reliable for LLM assessment?"
            ]
        }
    
    def get_all_queries(self):
        """Return all queries as a flat list"""
        all_queries = []
        for category, queries in self.queries.items():
            for query in queries:
                all_queries.append({
                    'query': query,
                    'category': category,
                    'id': len(all_queries) + 1
                })
        return all_queries
    
    def get_queries_by_category(self, category):
        """Get queries from specific category"""
        return self.queries.get(category, [])