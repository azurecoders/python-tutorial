user_action = input("Do you want to [1] Analyze Data or [2] Generate Text? > ")

if user_action == "1":
    print("Loading Pandas for data analytics...")
elif user_action == "2":
    print("Loading LLM for text generation...")
else:
    print("Invalid Choice. Defaulting to Data Analytics.")