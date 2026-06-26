def get_llm_response(user_prompt, temperature = 0.7):
    """
    Simulates calling an LLM
    Parameters:
        user_prompt (str): The input from the user.
        temperature (float): Controls randomnes. Default is 0.7
    Returns:
        str: The simulated AI response
    """

    simulated_response = f"Simulated AI thinking at temp {temperature}. You asked: {user_prompt}"
    return simulated_response

result = get_llm_response("Tell me a joke", 0.8)
print(result)