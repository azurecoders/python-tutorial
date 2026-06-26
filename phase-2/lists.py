models = ["GPT-4", "Claude-3", "Llama-2", "Gemini"]

first_model = models[0] # GPT-4
last_model = models[-1] # Gemini

# Slicing
top_two = models[0:2] # ["GPT-4", "Claude-3"]
last_two = models[-2:] # ["Llama-2", "Gemini"]

print(first_model)
print(last_model)

print(top_two)
print(last_two)

# Adding Items
models.append("Mistral")
print(models)

models.insert(1, "Gemini Pro")
print(models)

models.remove("Llama-2")
print(models)

print(models.pop())

del models[0]
print(models)

if "Gemini Pro" in models:
    print("Gemini Pro available")

num_models = len(models)
print(f"We have {num_models} models available")

models = ["GPT-4", "Claude-3", "Llama-2", "Gemini"]
for model in models:
    print(f"Loading {model}...")

# Using enumerate (when you need index)
for index, model in enumerate(models):
    print(f"Model {index + 1}: {model}")

tasks = ["summarize", "translate", "code"]
models = ["GPT-4", "Claude-3", "CodeLlama"]

for task, model in zip(tasks, models):
    print(f"Using {model} for {task}")