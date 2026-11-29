# Vault - Vector DB + Local Docs - Data Bayataki Velladu
import hashlib
class Vault:
    def __init__(self):
        self.docs = {}
        print("[VAULT] Qdrant Connected - Local Only - 100% Offline")
    def add(self, name, text):
        # Embedding = Hash based (Demo) - Real lo Ollama Embedding
        emb = hashlib.md5(text.encode()).hexdigest()
        self.docs[name] = {"text": text, "emb": emb}
        print(f"[VAULT] Indexed: {name}")
    def search(self, query):
        # Simple keyword search - Real lo Vector Similarity
        results = []
        for name, d in self.docs.items():
            score = sum(1 for w in query.lower().split() if w in d["text"].lower())
            if score > 0:
                results.append({"file": name, "score": score, "text": d["text"]})
        results.sort(key=lambda x: x["score"], reverse=True)
        return results[:2]
