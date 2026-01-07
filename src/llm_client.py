"""
AWS Bedrock Client for LLM interactions
"""
import os
import boto3
from dotenv import load_dotenv

load_dotenv()


class BedrockLLMClient:
    """
    Client for AWS Bedrock LLM Service
    Handles chat completions and streaming responses
    """
    
    def __init__(self):
        """Initialize AWS Bedrock client"""
        self.client = boto3.client(
            "bedrock-runtime",
            region_name=os.getenv("AWS_REGION", "us-east-1")
        )
        
        self.model_id = os.getenv("AWS_BEDROCK_MODEL_ID", "anthropic.claude-3-haiku-20240307-v1:0")
        
        print(f"✅ AWS Bedrock Client initialized (model: {self.model_id})")
    
    def generate_response(self, prompt: str, temperature: float = 0.7) -> str:
        """
        Generate a response using AWS Bedrock
        
        Args:
            prompt: The prompt to send to the model
            temperature: Sampling temperature (0.0 - 1.0)
            
        Returns:
            Generated response text
        """
        try:
            import json
            
            # Format request based on model type
            if "anthropic" in self.model_id:
                # Claude format
                body = json.dumps({
                    "anthropic_version": "bedrock-2023-05-31",
                    "max_tokens": 1000,
                    "temperature": temperature,
                    "messages": [
                        {"role": "user", "content": prompt}
                    ]
                })
            elif "llama" in self.model_id or "meta" in self.model_id:
                # Llama format
                body = json.dumps({
                    "prompt": prompt,
                    "temperature": temperature,
                    "top_p": 0.9,
                    "max_gen_len": 1000
                })
            elif "mistral" in self.model_id:
                # Mistral format
                body = json.dumps({
                    "prompt": prompt,
                    "temperature": temperature,
                    "top_p": 0.9,
                    "max_tokens": 1000
                })
            else:
                # Default to Claude format
                body = json.dumps({
                    "anthropic_version": "bedrock-2023-05-31",
                    "max_tokens": 1000,
                    "temperature": temperature,
                    "messages": [
                        {"role": "user", "content": prompt}
                    ]
                })
            
            response = self.client.invoke_model(
                modelId=self.model_id,
                body=body,
                contentType="application/json",
                accept="application/json"
            )
            
            raw = response["body"].read().decode()
            response_body = json.loads(raw) if raw else {}
            
            # Parse response based on model type with fallbacks
            if "anthropic" in self.model_id:
                content = response_body.get("content") or []
                if isinstance(content, list) and content:
                    txt = content[0].get("text") or ""
                    return txt.strip()
                return raw.strip()
            elif "llama" in self.model_id or "meta" in self.model_id:
                txt = response_body.get("generation") or ""
                if not txt and "generations" in response_body:
                    gens = response_body.get("generations") or []
                    if gens:
                        txt = gens[0].get("text") or ""
                if not txt and "outputs" in response_body:
                    outs = response_body.get("outputs") or []
                    if outs:
                        txt = outs[0].get("text") or ""
                return (txt or raw).strip()
            elif "mistral" in self.model_id:
                outs = response_body.get("outputs") or []
                if outs:
                    txt = outs[0].get("text") or ""
                    return txt.strip()
                return raw.strip()
            else:
                content = response_body.get("content") or []
                if isinstance(content, list) and content:
                    return (content[0].get("text") or "").strip()
                return raw.strip()
        
        except Exception as e:
            print(f"❌ Error generating response: {e}")
            return f"I apologize, but I encountered an error: {str(e)}"
    
    async def generate_response_stream(self, prompt: str, temperature: float = 0.7):
        """
        Generate streaming response for real-time chat
        
        Args:
            prompt: The prompt to send to the model
            temperature: Sampling temperature
            
        Yields:
            Response chunks as they arrive
        """
        try:
            import json
            
            body = json.dumps({
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": 1000,
                "temperature": temperature,
                "messages": [
                    {"role": "user", "content": prompt}
                ]
            })
            
            response = self.client.invoke_model_with_response_stream(
                modelId=self.model_id,
                body=body
            )
            
            for event in response.get("body"):
                chunk = json.loads(event["chunk"]["bytes"])
                if "delta" in chunk:
                    yield chunk["delta"]["text"]
        
        except Exception as e:
            yield f"Error: {str(e)}"
    
    def test_connection(self) -> bool:
        """Test the AWS Bedrock connection"""
        try:
            response = self.generate_response("Say 'Connection successful!' if you can read this.")
            return "successful" in response.lower()
        except:
            return False
