temperatures = []
for i in range(10):
    temperatures.append(i * 0.1)

# print(temperatures)

temperatures = [i * 0.1 for i in range(10)]
# print(temperatures)

predictions = [0.95, 0.45, 0.87, 0.32, 0.99]
high_confidence = [p for p in predictions if p > 0.8]
print(high_confidence)

model_names = ["gpt-4","claude-3", "llama-2"]
upper_names = [name.upper() for name in model_names if "gpt" in name]
print(upper_names)

models = ["GPT-4", "Claude-3", "Llama-2"]
temps = [0.7, 0.5, 0.9]

model_temp = {model: temp for model, temp in zip(models,temps)}
print(model_temp)

high_temp_models = {k: v for k,v in model_temp.items() if v > 0.6}
print(high_temp_models)