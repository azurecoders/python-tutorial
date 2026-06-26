models_responses = ["GPT-4","GPT-4", "Claude-3", "Claude-3", "Gemini"]
unique_models = set(models_responses)
print(unique_models)

active_models = {"GPT-4", "Claude-3", "Gemini"}
available_models = {"GPT-4", "Llama-2", "Mistral"}

common = active_models & available_models
print(common)

only_active = active_models - available_models
print(only_active)

all_models = active_models | available_models
print(all_models)