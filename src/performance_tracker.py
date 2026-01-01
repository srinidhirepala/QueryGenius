import time
import psutil
import os
from typing import Dict

class PerformanceTracker:
    def __init__(self):
        self.metrics = {}
        self.start_time = None
        self.start_memory = None
    
    def start_tracking(self, operation_name: str):
        """Start tracking performance for an operation"""
        self.start_time = time.time()
        self.start_memory = psutil.Process(os.getpid()).memory_info().rss / 1024 / 1024  # MB
        
    def end_tracking(self, operation_name: str, additional_info: Dict = None):
        """End tracking and store metrics"""
        end_time = time.time()
        end_memory = psutil.Process(os.getpid()).memory_info().rss / 1024 / 1024  # MB
        
        self.metrics[operation_name] = {
            'duration_seconds': end_time - self.start_time,
            'memory_used_mb': end_memory - self.start_memory,
            'peak_memory_mb': end_memory,
            **(additional_info or {})
        }
    
    def get_summary(self):
        """Get performance summary"""
        total_time = sum(m['duration_seconds'] for m in self.metrics.values())
        peak_memory = max(m['peak_memory_mb'] for m in self.metrics.values())
        
        return {
            'total_processing_time': total_time,
            'peak_memory_usage_mb': peak_memory,
            'operations': self.metrics
        }
    
    def generate_performance_report(self):
        """Generate performance report section"""
        summary = self.get_summary()
        
        report = f"""
## Performance Metrics

### System Efficiency
- **Total Processing Time**: {summary['total_processing_time']:.2f} seconds
- **Peak Memory Usage**: {summary['peak_memory_usage_mb']:.1f} MB
- **Average Query Time**: {summary['operations'].get('query_processing', {}).get('duration_seconds', 0):.3f} seconds
- **Throughput**: {1/summary['operations'].get('query_processing', {}).get('duration_seconds', 1):.1f} queries/second

### Resource Utilization
- **Memory Efficient**: Uses {summary['peak_memory_usage_mb']:.0f}MB for {summary['operations'].get('document_processing', {}).get('chunks_processed', 'N/A')} document chunks
- **Scalable Architecture**: FAISS vector database supports millions of documents
- **CPU Optimized**: Batch processing for embedding generation

"""
        return report