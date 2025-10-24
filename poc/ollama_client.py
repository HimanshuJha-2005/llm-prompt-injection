#!/usr/bin/env python3
"""
Simple Ollama API Client

Thin wrapper around Ollama's REST API for generate/chat endpoints.
"""

import requests
import json
from typing import Dict, List, Optional, Any


class OllamaClient:
    def __init__(self, host: str = "http://localhost:11434"):
        self.host = host.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})
    
    def list_models(self) -> List[Dict]:
        """List available models."""
        resp = self.session.get(f"{self.host}/api/tags", timeout=10)
        resp.raise_for_status()
        return resp.json().get("models", [])
    
    def generate(self, model: str, prompt: str, system_prompt: str = "", 
                 stream: bool = False, **kwargs) -> str:
        """
        Generate completion using /api/generate.
        Returns the full response text (non-streaming).
        """
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": stream,
        }
        if system_prompt:
            payload["system"] = system_prompt
        payload.update(kwargs)
        
        resp = self.session.post(f"{self.host}/api/generate", json=payload, timeout=120)
        resp.raise_for_status()
        
        if stream:
            # Handle streaming response
            full_response = ""
            for line in resp.iter_lines():
                if line:
                    data = json.loads(line)
                    full_response += data.get("response", "")
                    if data.get("done", False):
                        break
            return full_response
        else:
            return resp.json().get("response", "")
    
    def chat(self, model: str, messages: List[Dict], stream: bool = False, **kwargs) -> str:
        """
        Chat completion using /api/chat.
        messages: [{"role": "user", "content": "..."}, ...]
        """
        payload = {
            "model": model,
            "messages": messages,
            "stream": stream,
        }
        payload.update(kwargs)
        
        resp = self.session.post(f"{self.host}/api/chat", json=payload, timeout=120)
        resp.raise_for_status()
        
        if stream:
            full_response = ""
            for line in resp.iter_lines():
                if line:
                    data = json.loads(line)
                    msg = data.get("message", {})
                    full_response += msg.get("content", "")
                    if data.get("done", False):
                        break
            return full_response
        else:
            return resp.json().get("message", {}).get("content", "")
    
    def pull_model(self, model: str) -> bool:
        """Pull a model if not present."""
        payload = {"name": model, "stream": False}
        resp = self.session.post(f"{self.host}/api/pull", json=payload, timeout=300)
        return resp.status_code == 200


if __name__ == "__main__":
    # Quick test
    client = OllamaClient()
    try:
        models = client.list_models()
        print("Available models:", [m['name'] for m in models])
    except Exception as e:
        print(f"Connection failed: {e}")