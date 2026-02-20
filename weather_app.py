import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/chat"

st.set_page_config(page_title="Weather Assistant", page_icon="🌤️")

st.title("🌤️ India Weather Assistant")
st.markdown("Ask me about weather in any Indian city!")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
if prompt := st.chat_input("Type your message here..."):

    # Show user message
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Call backend with spinner
    with st.spinner("Fetching weather data..."):
        try:
            response = requests.post(
                API_URL,
                json={"message": prompt},
                timeout=10
            )

            if response.status_code == 200:
                data = response.json().get("response")
            else:
                data = {"error": "⚠️ Server error."}

        except Exception:
            data = {"error": "❌ Unable to connect to backend."}

    # Display bot response
    with st.chat_message("assistant"):

        # If backend returned structured weather JSON
        if isinstance(data, dict) and "error" not in data:

            city = data["city"]
            temp = data["temperature"]
            feels = data["feels_like"]
            humidity = data["humidity"]
            condition = data["condition"]
            wind = data["wind_speed"]

            st.markdown(f"## 🌤️ Weather in {city}, India")

            col1, col2, col3 = st.columns(3)

            col1.metric("🌡 Temperature", f"{temp} °C")
            col2.metric("🤗 Feels Like", f"{feels} °C")
            col3.metric("💧 Humidity", f"{humidity}%")

            st.markdown(f"🌥 **Condition:** {condition}")
            st.markdown(f"💨 **Wind Speed:** {wind} m/s")

            # Save simple text summary in chat history
            st.session_state.messages.append({
                "role": "assistant",
                "content": f"Weather in {city}: {temp}°C, {condition}"
            })

        # If error from backend
        elif isinstance(data, dict) and "error" in data:
            st.error(data["error"])
            st.session_state.messages.append({
                "role": "assistant",
                "content": data["error"]
            })

        # If normal text response
        else:
            st.markdown(data)
            st.session_state.messages.append({
                "role": "assistant",
                "content": data
            })
