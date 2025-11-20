"""AI service for interacting with Gemini and Ollama models"""
import httpx
from typing import List, Dict, Any, Optional
from app.config import get_settings

settings = get_settings()


class AIService:
    """Service for AI model interactions"""
    
    def __init__(self):
        self.settings = settings
        self.ollama_url = settings.ollama_base_url
    
    async def generate_summary_gemini(self, text: str) -> Dict[str, Any]:
        """Generate summary using Gemini"""
        try:
            import google.generativeai as genai
            
            genai.configure(api_key=settings.google_api_key)
            model = genai.GenerativeModel('gemini-1.5-flash')
            
            prompt = f"""Analyze this research paper and provide:
1. A concise 2-3 sentence summary
2. 5 key points (as bullet points)
3. 5 relevant tags/topics

Paper text:
{text[:8000]}  # Limit to avoid token limits

Format your response as JSON:
{{
  "summary": "...",
  "key_points": ["point1", "point2", ...],
  "tags": ["tag1", "tag2", ...]
}}
"""
            
            response = model.generate_content(prompt)
            
            # Parse JSON from response
            import json
            result_text = response.text.strip()
            # Remove markdown code blocks if present
            if result_text.startswith("```json"):
                result_text = result_text[7:]
            if result_text.startswith("```"):
                result_text = result_text[3:]
            if result_text.endswith("```"):
                result_text = result_text[:-3]
            
            result = json.loads(result_text.strip())
            return result
            
        except Exception as e:
            print(f"Error with Gemini: {e}")
            return {
                "summary": "Error generating summary",
                "key_points": [],
                "tags": []
            }
    
    async def generate_summary_ollama(self, text: str, model: str = "llama3.1") -> Dict[str, Any]:
        """Generate summary using Ollama"""
        try:
            async with httpx.AsyncClient(timeout=60.0) as client:
                prompt = f"""Analyze this research paper and provide:
1. A concise 2-3 sentence summary
2. 5 key points (as bullet points)
3. 5 relevant tags/topics

Paper text:
{text[:4000]}

Format your response as JSON:
{{
  "summary": "...",
  "key_points": ["point1", "point2", ...],
  "tags": ["tag1", "tag2", ...]
}}
"""
                
                response = await client.post(
                    f"{self.ollama_url}/api/generate",
                    json={
                        "model": model,
                        "prompt": prompt,
                        "stream": False,
                        "format": "json"
                    }
                )
                
                if response.status_code == 200:
                    import json
                    result = response.json()
                    return json.loads(result["response"])
                else:
                    return {
                        "summary": "Error generating summary",
                        "key_points": [],
                        "tags": []
                    }
                    
        except Exception as e:
            print(f"Error with Ollama: {e}")
            return {
                "summary": "Error generating summary",
                "key_points": [],
                "tags": []
            }
    
    async def generate_embeddings_gemini(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings using Gemini"""
        try:
            import google.generativeai as genai
            
            genai.configure(api_key=settings.google_api_key)
            
            embeddings = []
            for text in texts:
                result = genai.embed_content(
                    model="models/text-embedding-004",
                    content=text,
                    task_type="retrieval_document"
                )
                embeddings.append(result['embedding'])
            
            return embeddings
            
        except Exception as e:
            print(f"Error generating embeddings: {e}")
            return [[0.0] * 768 for _ in texts]  # Return zero vectors on error
    
    async def generate_embeddings_ollama(self, texts: List[str], model: str = "nomic-embed-text") -> List[List[float]]:
        """Generate embeddings using Ollama"""
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                embeddings = []
                for text in texts:
                    response = await client.post(
                        f"{self.ollama_url}/api/embeddings",
                        json={
                            "model": model,
                            "prompt": text
                        }
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        embeddings.append(result["embedding"])
                    else:
                        embeddings.append([0.0] * 768)
                
                return embeddings
                
        except Exception as e:
            print(f"Error generating embeddings: {e}")
            return [[0.0] * 768 for _ in texts]
    
    async def answer_question(self, question: str, context_chunks: List[str], model: str = "gemini") -> str:
        """Answer a question based on context chunks"""
        context = "\n\n".join(context_chunks)
        
        if model == "gemini":
            return await self._answer_question_gemini(question, context)
        else:
            return await self._answer_question_ollama(question, context)
    
    async def _answer_question_gemini(self, question: str, context: str) -> str:
        """Answer question using Gemini"""
        try:
            import google.generativeai as genai
            
            genai.configure(api_key=settings.google_api_key)
            model = genai.GenerativeModel('gemini-1.5-flash')
            
            prompt = f"""Based on the following research context, answer the question.
If the answer is not in the context, say so.

Context:
{context[:6000]}

Question: {question}

Answer:"""
            
            response = model.generate_content(prompt)
            return response.text
            
        except Exception as e:
            print(f"Error answering question: {e}")
            return "Error generating answer"
    
    async def _answer_question_ollama(self, question: str, context: str) -> str:
        """Answer question using Ollama"""
        try:
            async with httpx.AsyncClient(timeout=60.0) as client:
                prompt = f"""Based on the following research context, answer the question.
If the answer is not in the context, say so.

Context:
{context[:4000]}

Question: {question}

Answer:"""
                
                response = await client.post(
                    f"{self.ollama_url}/api/generate",
                    json={
                        "model": "llama3.1",
                        "prompt": prompt,
                        "stream": False
                    }
                )
                
                if response.status_code == 200:
                    result = response.json()
                    return result["response"]
                else:
                    return "Error generating answer"
                    
        except Exception as e:
            print(f"Error answering question: {e}")
            return "Error generating answer"


# Singleton instance
ai_service = AIService()

