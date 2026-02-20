import requests

API_URL = "http://127.0.0.1:8000/chat"


print("🌤️  Weather Assistant (India)")
print("Type 'exit' to quit\n")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye 👋")
        break

    try:
        response = requests.post(
            API_URL,
            json={"message": user_input},
            timeout=10
        )

        if response.status_code == 200:
            data = response.json()
            print("\nBot:", data.get("response"))
            print("-" * 40)
        else:
            print("Server Error:", response.status_code)
            print(response.text)

    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend. Is FastAPI running?")
    except requests.exceptions.Timeout:
        print("⏳ Request timed out.")
    except Exception as e:
        print("Unexpected Error:", e)
