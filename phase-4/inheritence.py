class BaseAIProvider:
    """Base Class for All AI Providers"""
    
    def __init__(self, model_name, temperature = 0.7):
        self.model_name = model_name
        self.temperature = temperature
        self.usage = {"tokens": 0, "cost": 0.0}
    
    def generate(self):
        """Generate a response (to be overwritten)"""
        raise NotImplementedError("Subclasses must implement generate()")

    def log_usage(self,tokens,cost):
        """Track usage"""
        self.usage["tokens"] += tokens
        self.usage["cost"] += cost

class OpenAIAgent(BaseAIProvider):
    def __init__(self,model_name="gpt-4", temperature=0.7,api_key=None):
        super().__init__(model_name=model_name, temperature=temperature) # Call parent constructor
        self.api_key = api_key
    
    def generate(self, prompt):
        """Implement Open-AI specific generation"""
        print(f"Calling OpenAI: {self.model_name}")
        tokens = len(prompt.split()) * 10
        cost = tokens * 0.00003
        self.log_usage(tokens=tokens, cost=cost)
        return f"OpenAI response to: {prompt}"

class AnthropicAgent(BaseAIProvider):
    def __init__(self, model_name="claude-3-sonnet", temperature=0.7, api_key=None):
        super().__init__(model_name=model_name, temperature=temperature)
        self.api_key = api_key
    
    def generate(self, prompt):
        """Implement Anthropic specific generation"""
        print(f"Calling Anthropic: {self.model_name}")
        tokens = len(prompt.split()) * 15
        cost = tokens * 0.00004
        self.log_usage(tokens=tokens,cost=cost)
        return f"Anthropic response to: {prompt}"

agents = [
    OpenAIAgent("gpt-4", 0.7),
    AnthropicAgent("claude-3-sonnet",0.5)
]

for agent in agents:
    response = agent.generate("What is Python?")
    print(f"Response: {response}")
    print(f"Usage: {agent.usage}\n")