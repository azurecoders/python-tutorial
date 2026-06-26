# is_chatting = True

# while is_chatting:
#     user_input = input("You: ")
#     if user_input.lower() == "exit" or user_input.lower() == "quit":
#         print("Goodbye! Shutting down agent.")
#         is_chatting = False
#     else:
#         print(f"Agent processing your request: '{user_input}'...")

document_chunks = ["Doc1: AI rules", "Doc2: Python rules", "Doc3: FastAPI rules"]

for chunk in document_chunks:
    print(f"Vectorizing {chunk}")