model_config = {
    "name": "GPT-4-Turbo",
    "temperature": 0.7,
    "max_tokens": 4096,
    "top_p": 0.9,
    "model_family": "OpenAI"
}

name = model_config["name"] # GPT-4-Turbo
temp = model_config.get("temperature", 0.5) # 0.7 (with 0.5 as fallback)

model_config["frequency_penalty"] = 0.3 # Add new key
model_config["temperature"] = 0.5 # Update existing key

print(model_config)

if "max_tokens" in model_config:
    print(f"Max tokens: {model_config["max_tokens"]}")


for key in model_config:
    print(f"{key}: {model_config[key]}")

for key, value in model_config.items():
    print(f"{key}: {value}")

keys = model_config.keys()
values = model_config.values()

print(keys)
print(values)