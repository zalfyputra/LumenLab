"""Seed database with sample data for testing"""
from datetime import datetime, timedelta
from app.database import SessionLocal, init_db
from app.models import Paper, Note, Experiment, Model, PaperStatus, ExperimentStatus


def seed_database():
    """Seed the database with sample data"""
    
    # Initialize database
    init_db()
    
    db = SessionLocal()
    
    try:
        # Clear existing data (optional)
        print("Clearing existing data...")
        db.query(Note).delete()
        db.query(Experiment).delete()
        db.query(Model).delete()
        db.query(Paper).delete()
        db.commit()
        
        # Seed Papers
        print("Seeding papers...")
        papers = [
            Paper(
                title="Attention Is All You Need",
                authors="Vaswani, Shazeer, Parmar, et al.",
                year=2017,
                source="arXiv",
                source_url="https://arxiv.org/abs/1706.03762",
                abstract="The dominant sequence transduction models are based on complex recurrent or convolutional neural networks...",
                raw_text="The Transformer architecture uses self-attention mechanisms...",
                ai_summary="Introduced the Transformer architecture, revolutionizing NLP with self-attention mechanisms instead of recurrence.",
                ai_key_points=[
                    "Proposes Transformer architecture based solely on attention",
                    "Eliminates recurrence and convolutions",
                    "Achieves state-of-the-art on translation tasks",
                    "Enables parallel processing of sequences",
                    "Foundation for modern LLMs like GPT and BERT"
                ],
                ai_tags=["Transformers", "NLP", "Architecture", "Attention"],
                status=PaperStatus.DEEP_READ,
                last_touched=datetime.utcnow() - timedelta(days=2)
            ),
            Paper(
                title="Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks",
                authors="Lewis, Perez, Piktus, et al.",
                year=2020,
                source="arXiv",
                source_url="https://arxiv.org/abs/2005.11401",
                abstract="Large pre-trained language models have been shown to store factual knowledge...",
                raw_text="RAG combines retrieval with generation for improved accuracy...",
                ai_summary="Combines retrieval with generation for improved factual accuracy in language models.",
                ai_key_points=[
                    "Augments generation with retrieved documents",
                    "Improves factual accuracy over pure generation",
                    "Uses dense retrieval (DPR) for document selection",
                    "Applicable to knowledge-intensive tasks",
                    "Reduces hallucination in LLM outputs"
                ],
                ai_tags=["RAG", "Retrieval", "LLMs", "Knowledge"],
                status=PaperStatus.UNREAD,
                last_touched=datetime.utcnow() - timedelta(days=7)
            ),
            Paper(
                title="CLIP: Learning Transferable Visual Models From Natural Language Supervision",
                authors="Radford, Kim, Hallacy, et al.",
                year=2021,
                source="arXiv",
                source_url="https://arxiv.org/abs/2103.00020",
                abstract="State-of-the-art computer vision systems are trained to predict a fixed set of predetermined object categories...",
                raw_text="CLIP learns visual concepts from natural language supervision...",
                ai_summary="Vision-language model trained on image-text pairs for zero-shot image classification.",
                ai_key_points=[
                    "Trains on 400M image-text pairs from the internet",
                    "Enables zero-shot transfer to downstream tasks",
                    "Learns visual concepts from natural language",
                    "Competitive with supervised models",
                    "Foundation for multimodal AI systems"
                ],
                ai_tags=["Vision", "Multimodal", "CLIP", "Zero-shot"],
                status=PaperStatus.DEEP_READ,
                last_touched=datetime.utcnow() - timedelta(days=5)
            ),
            Paper(
                title="LangChain: Building Applications with LLMs",
                authors="Chase, et al.",
                year=2023,
                source="Documentation",
                source_url="https://python.langchain.com/",
                abstract="LangChain is a framework for developing applications powered by language models...",
                raw_text="LangChain provides chains, agents, and tools for LLM applications...",
                ai_summary="Framework for developing applications powered by language models with chains and agents.",
                ai_key_points=[
                    "Provides composable building blocks for LLM apps",
                    "Supports chains for multi-step workflows",
                    "Enables agents with tool use",
                    "Integrates with many LLM providers",
                    "Facilitates RAG and conversational AI"
                ],
                ai_tags=["LLMs", "Framework", "Tools", "Agents"],
                status=PaperStatus.SKIMMING,
                last_touched=datetime.utcnow() - timedelta(days=3)
            ),
        ]
        
        db.add_all(papers)
        db.commit()
        
        # Seed Notes
        print("Seeding notes...")
        notes = [
            Note(
                title="RAG Implementation Notes",
                content="Key insights from implementing RAG: chunk size matters significantly (512 tokens works well), embedding model choice impacts retrieval quality (text-embedding-004 is excellent), hybrid search (dense + sparse) often outperforms pure dense retrieval.",
                paper_id=2,
                tags=["RAG", "Implementation", "Best Practices"],
                ai_generated=False
            ),
            Note(
                title="Transformer Architecture Summary",
                content="AI-generated summary: The Transformer uses self-attention mechanisms to process sequences in parallel. Key components: Multi-head attention allows focusing on different aspects, positional encoding provides sequence order information, feed-forward networks process each position independently.",
                paper_id=1,
                tags=["Transformers", "Architecture", "AI Summary"],
                ai_generated=True
            ),
            Note(
                title="Experiment Ideas for Multi-Modal RAG",
                content="Ideas to explore: 1) Combining CLIP embeddings with text embeddings for image-text retrieval, 2) Cross-modal retrieval strategies (text query → image results), 3) Fusion techniques for combining image and text similarity scores, 4) Evaluation metrics for multimodal RAG quality.",
                paper_id=None,
                tags=["Ideas", "Multimodal", "RAG"],
                ai_generated=False
            ),
        ]
        
        db.add_all(notes)
        db.commit()
        
        # Seed Experiments
        print("Seeding experiments...")
        experiments = [
            Experiment(
                name="RAG Chunk Size Optimization",
                description="Testing different chunk sizes (256, 512, 1024 tokens) for retrieval quality",
                model_name="Gemini 1.5 Pro",
                config_json={
                    "chunk_sizes": [256, 512, 1024],
                    "overlap": 50,
                    "embedding_model": "text-embedding-004"
                },
                metrics_json={
                    "accuracy": 0.87,
                    "latency_ms": 245,
                    "best_chunk_size": 512
                },
                status=ExperimentStatus.RUNNING
            ),
            Experiment(
                name="Local vs Cloud LLM Comparison",
                description="Comparing Llama 3.1 (local) vs Gemini for summarization tasks",
                model_name="Llama 3.1 70B",
                config_json={
                    "models": ["llama3.1:70b", "gemini-1.5-flash"],
                    "task": "summarization",
                    "dataset_size": 100
                },
                metrics_json={
                    "accuracy": 0.82,
                    "latency_ms": 890,
                    "cost_per_1k": 0.0
                },
                status=ExperimentStatus.COMPLETED,
                completed_at=datetime.utcnow() - timedelta(days=3)
            ),
            Experiment(
                name="Multi-Query Retrieval",
                description="Generating multiple queries for improved retrieval coverage",
                model_name="Gemini 1.5 Flash",
                config_json={
                    "num_queries": 3,
                    "fusion_method": "reciprocal_rank"
                },
                metrics_json={
                    "accuracy": 0.91,
                    "latency_ms": 180,
                    "coverage_improvement": 0.23
                },
                status=ExperimentStatus.RUNNING
            ),
        ]
        
        db.add_all(experiments)
        db.commit()
        
        # Seed Models
        print("Seeding models...")
        models = [
            Model(
                name="Gemini 1.5 Pro",
                provider="Google AI",
                model_type="cloud",
                description="Advanced reasoning and long context understanding",
                config_json={"max_tokens": 2097152, "temperature": 0.7},
                use_cases=["Summarization", "Q&A", "Complex reasoning"],
                performance_metrics={"speed": "Fast", "quality": "Excellent"},
                cost="$0.0035/1K tokens",
                is_active=True
            ),
            Model(
                name="Gemini 1.5 Flash",
                provider="Google AI",
                model_type="cloud",
                description="Fast and efficient for high-volume tasks",
                config_json={"max_tokens": 1048576, "temperature": 0.7},
                use_cases=["Tagging", "Quick summaries", "Embeddings"],
                performance_metrics={"speed": "Very Fast", "quality": "Good"},
                cost="$0.00035/1K tokens",
                is_active=True
            ),
            Model(
                name="Llama 3.1 70B",
                provider="Ollama (Local)",
                model_type="local",
                description="Open-source model for privacy-sensitive tasks",
                config_json={"context_length": 128000, "temperature": 0.7},
                use_cases=["Local processing", "Offline work", "Custom fine-tuning"],
                performance_metrics={"speed": "Medium", "quality": "Very Good"},
                cost="Free (local compute)",
                is_active=True
            ),
            Model(
                name="text-embedding-004",
                provider="Google AI",
                model_type="cloud",
                description="High-quality embeddings for semantic search",
                config_json={"dimensions": 768},
                use_cases=["Semantic search", "Similarity", "Clustering"],
                performance_metrics={"speed": "Fast", "quality": "Excellent"},
                cost="$0.00001/1K tokens",
                is_active=True
            ),
        ]
        
        db.add_all(models)
        db.commit()
        
        print("✅ Database seeded successfully!")
        print(f"  - {len(papers)} papers")
        print(f"  - {len(notes)} notes")
        print(f"  - {len(experiments)} experiments")
        print(f"  - {len(models)} models")
        
    except Exception as e:
        print(f"❌ Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()

