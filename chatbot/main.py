import requests

API_URL = "https://project-cfav.onrender.com/secondlife-bot"  # Your Render endpoint
SHARED_SECRET = "CHANGE_ME"  # Replace with your actual shared secret

def get_api_response(user_input, user_id="python_user", user_name="PythonUser"):
    payload = {
        "avatar_id": user_id,
        "avatar_name": user_name,
        "message": user_input
    }
    headers = {
        "Content-Type": "application/json",
        "X-Auth": SHARED_SECRET
    }
    try:
        response = requests.post(API_URL, json=payload, headers=headers, timeout=10)
        if response.status_code == 200:
            reply = response.text
            return reply[:900]
        else:
            return f"Sorry—my brain’s offline. HTTP {response.status_code} | {response.text[:180]}"
    except Exception as e:
        return f"Sorry—my brain’s offline. Exception: {e}"

def main():
    print("Welcome to the AI Chatbot! Type 'quit' to exit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == 'quit':
            print("Chatbot: Goodbye!")
            break
        response = get_api_response(user_input)
        print(f"Chatbot: {response}")

if __name__ == "__main__":
    main()