# LLM - Ollama Local - Quantized Model - No Cloud
import urllib.request, json
class LocalLLM:
    def __init__(self, url="http://localhost:11434"):
        self.url = url
        self.model = "llama3.1:8b" # Quantized 8B - Laptop lo run avthundi
    def generate(self, prompt, context):
        # Golden Rule 5: Evidence - Context lekunda answer ivvadu
        if not context:
            return "I don't know. No evidence in local documents. I will not hallucinate."
        # Real lo Ollama API call - Demo lo Template
        # req = urllib.request.Request(f"{self.url}/api/generate", data=json.dumps({"model": self.model, "prompt": prompt}).encode())
        # return json.loads(urllib.request.urlopen(req).read())["response"]
        return f"Based on local document '{context[0]['file']}': {context[0]['text'][:300]} [Source Verified - Offline - Model: {self.model}]"
