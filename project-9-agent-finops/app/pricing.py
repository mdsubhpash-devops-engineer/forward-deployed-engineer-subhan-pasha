# Pricing - Per 1000 Tokens - INR lo
PRICING = {
    "gpt-4o": {"input": 0.42, "output": 1.25},
    "gpt-4o-mini": {"input": 0.012, "output": 0.05},
    "claude-3-sonnet": {"input": 0.25, "output": 1.25},
    "llama-3-local": {"input": 0.0, "output": 0.0},
}
def cost_for(model, input_tokens, output_tokens):
    p = PRICING.get(model, PRICING["gpt-4o-mini"])
    return (input_tokens/1000)*p["input"] + (output_tokens/1000)*p["output"]
