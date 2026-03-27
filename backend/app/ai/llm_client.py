"""
LLM Client

Pluggable client for OpenAI, Gemini, or mock LLM providers.
"""

import openai
import google.generativeai as genai
from typing import Optional

from app.config import settings


class LLMClient:
    """LLM client abstraction for multiple providers."""
    
    def __init__(self):
        self.provider = settings.LLM_PROVIDER
        
        if self.provider == "openai":
            openai.api_key = settings.OPENAI_API_KEY
            self.model = settings.LLM_MODEL
        elif self.provider == "gemini":
            genai.configure(api_key=settings.GEMINI_API_KEY)
            self.model = genai.GenerativeModel(settings.LLM_MODEL)
        elif self.provider == "mock":
            self.model = None
        else:
            raise ValueError(f"Unsupported LLM provider: {self.provider}")
    
    async def generate_text(self, prompt: str) -> str:
        """
        Generate text using the configured LLM provider.
        
        Args:
            prompt: Input prompt
        
        Returns:
            Generated text
        """
        if self.provider == "openai":
            response = await openai.ChatCompletion.acreate(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=1000
            )
            return response.choices[0].message.content
        
        elif self.provider == "gemini":
            response = await self.model.generate_content_async(prompt)
            return response.text
        
        elif self.provider == "mock":
            return self._generate_mock_response(prompt)
        
        return ""
    
    def _generate_mock_response(self, prompt: str) -> str:
        """Generate a mock response for testing."""
        if "attack scenario" in prompt.lower():
            return """
            This is a simulated phishing attack targeting employee credentials.
            The attacker crafts convincing emails impersonating IT support.
            Initial access gained through credential harvesting.
            """
        return "Mock AI response for educational purposes."


# Create global LLM client instance
llm_client = LLMClient()
