# def select_ai_model(task, creativity_level):
#     temperature = 0.7
#     if creativity_level == "high":
#         temperature = 0.9
#     elif creativity_level == "medium":
#         temperature = 0.6
#     elif creativity_level == "low":
#         temperature = 0.1
#     else:
#         temperature = "Invalid Input"

#     model = "GPT-4-Turbo"
#     if task == "summarization":
#         model = "GPT-4-Turbo" 
#     elif task == "translation":
#         model = "Claude-3-Haiku"
#     elif task == "coding":
#         model = "CodeLlama-70B"
#     else:
#         model = "Unknown model"


#     return model, temperature

# print("Welcome to AI Model Selector")

# user_name = input("What should I call you? > ")

# while True:
#     print("\n" + "-" * 30)

#     task = input("What task? (summarization, translation, coding) > ").lower()

#     if task == "exit" or task == "quit":
#         break;

#     creativity = input("Creativity? (low, medium, high) > ").lower()

#     model, temperature = select_ai_model(task, creativity_level=creativity)

#     print(f"{user_name}, you should use {model} with a temperature of {temperature}")

# print("Goodbye!")

def select_ai_model(task, creativity_level):
    """
    Selects the best AI model based on the task and creativity level

    Args:
    task (str): The task type ('summarization', 'translation' 'coding')
    creativity_level (str): The creativity level ('high', 'medium', 'low')

    Returns:
    tuple: (model_name, temperature) where temperature is always a float

    Raises:
    ValueError: If invalid inputs are provided
    """

    temperature_map = {
        "low": 0.1,
        "medium": 0.7,
        "high": 0.9
    }

    temperature = temperature_map.get(creativity_level, 0.7)

    model_map = {
        "summarization": "GPT-4-Turbo",
        "translation": "Claude-3-Haiku",
        "coding": "CodeLlama-70B"
    }

    model = model_map.get(task, "GPT-4-Turbo")

    return model, temperature

def explain_decision(model):
    decision_map = {
         "GPT-4-Turbo": "For summarization tasks, GPT-4-Turbo excels at understanding context and generating concise, accurate summaries of long documents.",
    
        "Claude-3-Haiku": "For translation tasks, Claude-3-Haiku provides fast, reliable, and high-quality multilingual translations while preserving the original meaning, tone, and context of the text.",
    
        "CodeLlama-70B": "For coding tasks, CodeLlama-70B is specifically optimized for software development, code generation, debugging, code completion, and understanding programming concepts across multiple languages." 
    }

    return decision_map.get(model)



def get_valid_input(prompt, valid_options):
    """
    Helper function used to validate user input based on the set of options

    Args:
    prompt (str): Question to ask from user
    valid_options (list): A list of acceptable answers

    Returns:
    str: The validated user input
    """
    while True:
        user_input = input(prompt).lower()
        if user_input in valid_options or user_input in ["exit", "quit"]:
            return user_input
        print(f"Invalid Input. Please choose from: {', '.join(valid_options)}")
    
print("🚀 Welcome to the AI Model Selector!")
print("Type 'exit' or 'quit' at any time to leave.\n")

user_name = input("What should I call you? > ")

while True:
    print("\n" + "=" * 50)

    task = get_valid_input("What task? (summarization, translation, coding) > ",  ["summarization", "translation","coding"])

    if task in ["exit", "quit"]:
        break
    
    creativity = get_valid_input("Creativity? (low, medium, high) > ", ["low","medium","high"])

    if creativity in ["exit", "quit"]:
        break

    model, temperature = select_ai_model(task=task, creativity_level=creativity)

    print(f"\n✅ {user_name}, here's your AI configuration:")
    print(f"   📦 Model: {model}")
    print(f"   🌡️  Temperature: {temperature}")
    print(f"   📝 Task: {task.capitalize()}")

    explanation = get_valid_input("Detailed explanation? (yes/no) > ", ["yes", "no", "y", "n"])

    if explanation in ["yes", "y"]:
        decision = explain_decision(model=model)
        print(f"Yes here's why\n{decision}")

print("\n👋 Goodbye! Keep building awesome AI agents!")
