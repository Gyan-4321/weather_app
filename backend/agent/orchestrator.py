import os
from dotenv import load_dotenv

from langchain_openai import AzureChatOpenAI

from backend.agent.memory import memory
from backend.tools.weather_search import get_weather   # NEW WEATHER TOOL


# ---------------------------------------------------
# Load Environment
# ---------------------------------------------------
load_dotenv(dotenv_path="C:/DevOps/weather-ai-agent/.env")

required_vars = [
    "AZURE_OPENAI_API_KEY",
    "AZURE_OPENAI_ENDPOINT",
    "AZURE_OPENAI_DEPLOYMENT_NAME",
    "AZURE_OPENAI_API_VERSION",
]

missing = [var for var in required_vars if not os.getenv(var)]
if missing:
    raise EnvironmentError(f"Missing environment variables: {missing}")


# ---------------------------------------------------
# Initialize LLM
# ---------------------------------------------------
llm = AzureChatOpenAI(
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    temperature=0
)


# ---------------------------------------------------
# Intent Detection
# ---------------------------------------------------
def detect_intent(message: str):
    message = message.lower()

    if "weather" in message or "temperature" in message or "forecast" in message:
        return "weather_search"

    return "general"


# ---------------------------------------------------
# General Chat
# ---------------------------------------------------
def handle_general_chat(user_input: str) -> str:
    response = llm.invoke(user_input)
    return response.content


# ---------------------------------------------------
# Router
# ---------------------------------------------------
def process_query(message: str):
    intent = detect_intent(message)

    if intent == "weather_search":
        return get_weather(message)

    else:
        return handle_general_chat(message)
    

# below is the code for only search weather related content and it skip the general search like chatgpt
# def process_query(message: str):
#     intent = detect_intent(message)

#     if intent == "weather_search":
#         return get_weather(message)

#     else:
#         return {
#             "error": "❌ I can only provide weather information for Indian cities."
#         }


# for intent detection only for weather search
# def detect_intent(message: str):
#     message = message.lower()

#     weather_keywords = ["weather", "temperature", "forecast"]

#     for word in weather_keywords:
#         if word in message:
#             return "weather_search"

#     return "invalid"


