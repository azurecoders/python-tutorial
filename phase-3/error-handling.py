# try:
#     result = 10/0
# except ZeroDivisionError:
#     print("Cannot divide by zero")
# except Exception as e:
#     print(f"Unexpected error: {e}")
# else:
#     print(f"Result: {result}")
# finally:
#     print("Cleanup complete")

import random
import time

class RateLimitError(Exception):
    pass

class ServerError(Exception):
    pass

def simulate_api_call(prompt):
    """
    Simulates an LLM API Call
    Randomly succeeds or raises differet exceptions
    """

    print(f"Sending prompt: {prompt}")

    outcome = random.choice([
        "success",
        "connection",
        "rate_limit",
        "server"
    ])

    if outcome == "success":
        return f"AI Response: '{prompt}' has been processed successfully"
    elif outcome == "connection":
        raise ConnectionError("Unable to connect to the server")
    elif outcome == "rate_limit":
        raise RateLimitError("Too many requests")
    elif outcome == "server":
        raise ServerError("Internal server error (500)")

def call_llm_api_with_retry(prompt, max_retries = 3):
    """
    Call an LLM API with automatic retry
    """

    for attempt in range(max_retries):
        try:
            response = simulate_api_call(prompt)
            print("Success")
            return response
        except ConnectionError as e:
            print(f"Connection Error: {e}")
            print(f"Retry: {attempt+1}/{max_retries}")
            time.sleep(2**attempt)
        except RateLimitError as e:
            print(f"Rate Limited: {e}")
            print(f"Retry: {attempt+1}/{max_retries}")
            time.sleep(5)
        except ServerError as e:
            print(f"Server Error: {e}")
            print("Retrying...")
            time.sleep(3)
        except Exception as e:
            print(f"Unexpected error: {e}")
            return None

    print("All retry attemps failed")
    return None

response = call_llm_api_with_retry("Explain what RabbitMQ is.")

print("\nFinal Result:")
print(response)