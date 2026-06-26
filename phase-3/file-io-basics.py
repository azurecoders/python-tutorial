# with open("output.txt", "w") as file:
#     file.write("Welcome to Level 3\n")
#     file.write("This is our first saved file")

# with open("output.txt", "r") as file:
#     content = file.read()
#     print(content)

# with open("output.txt","r") as file:
#     for line in file:
#         print(f"Line: {line.strip()}")

from datetime import datetime

def save_ai_response(prompt, response, filename="ai_log.txt"):
    with open(filename, "a") as file:
        file.write("=" * 50 + "\n")
        file.write(f"Prompt: {prompt}\n")
        file.write(f"Response: {response}\n")
        file.write(f"Timestamp: {datetime.now()}\n")
        file.write("=" * 50 + "\n")

save_ai_response("What is JavaScript?", "JavaScript is a language which can work on both client side and server side")
