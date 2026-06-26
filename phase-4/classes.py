# class ModelConfig:
#     """Config for an AI Model"""

#     default_temperature = 0.7

#     def __init__(self, model_name,temperature=0.7, max_tokens=4096):
#         self.model_name = model_name
#         self.temperature = temperature
#         self.max_tokens = max_tokens
#         self.is_loaded = False

#     def display_config(self):
#         """Print the configuration"""
#         print(f"Model: {self.model_name}")
#         print(f"Temperature: {self.temperature}")
#         print(f"Max Tokens: {self.max_tokens}")
#         print(f"Loaded: {self.is_loaded}")

# gpt_config = ModelConfig("GPT-4", temperature=0.9)
# claude_config = ModelConfig("Claude-3", temperature=0.5, max_tokens=8192)

# print(gpt_config)
# print(gpt_config.model_name)
# print(claude_config.temperature)

# gpt_config.display_config()

class LLMConfig:
    def __init__(self, model_name="gpt-3.5-turbo", temperature=0.7,top_p=1.0):
        self.model_name = model_name
        self.temperature = temperature
        self.top_p = top_p
        self.stop = None

    def to_dict(self):
        """Converting config to dictionary"""
        return {
            "model":self.model_name,
            "temperature":self.temperature,
            "top_p": self.top_p
        }

config = LLMConfig(temperature=0.9)
print(config.to_dict())