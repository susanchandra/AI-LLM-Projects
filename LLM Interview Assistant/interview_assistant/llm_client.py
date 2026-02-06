import os
import json
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env file (if it exists)
load_dotenv()

class LLMClient:
    """
    A wrapper client for interacting with Large Language Models (LLMs).
    Defaults to OpenAI, but designed to be modular.
    """
    def __init__(self, api_key=None, model="gpt-3.5-turbo"):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.model = model
        self.client = None

        if self.api_key:
            self.client = OpenAI(api_key=self.api_key)
        else:
            print("⚠️  Warning: No OPENAI_API_KEY found. LLM features will fail unless mocked.")

    def get_completion(self, system_prompt, user_prompt, temperature=0.7):
        """
        Get a completion from the LLM. 
        """
        if not self.client:
            # Fallback for testing without API key (simulated response)
            return self._mock_response(user_prompt)

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=temperature
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error communicating with LLM: {str(e)}"

    def get_json_completion(self, system_prompt, user_prompt):
        """
        Forces the LLM to return JSON (using JSON mode if available or prompting).
        """
        # For simple compatibility, we'll just ask nicely in the prompt and parse.
        # In a production app, we'd use response_format={"type": "json_object"}
        content = self.get_completion(system_prompt, user_prompt)
        try:
            # Attempt to clean potential markdown wrapping locally before parsing
            cleaned = content.replace("```json", "").replace("```", "").strip()
            return json.loads(cleaned)
        except json.JSONDecodeError:
            print(f"Failed to parse JSON. Raw output:\n{content}")
            return {}

    def _mock_response(self, prompt):
        """
        A simple mock response generator for testing purposes when no API key is present.
        """
        if "generate" in prompt.lower(): # Guessing it's question generation
            return json.dumps({
                "questions": [
                    {"id": 1, "type": "technical", "text": "Explain the difference between a list and a tuple in Python."},
                    {"id": 2, "type": "behavioral", "text": "Describe a time you solved a difficult bug."},
                    {"id": 3, "type": "technical", "text": "What is a decorator in Python?"}
                ]
            })
        else: # Guessing it's evaluation
            return json.dumps({
                "score": 8,
                "strengths": ["Clear explanation", "Good examples"],
                "weaknesses": ["Could be more concise"],
                "suggestions": ["Mention edge cases"]
            })
