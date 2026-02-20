from langchain.tools import tool

@tool
def search_trains(from_station: str, to_station: str, date: str) -> str:
    """Search trains between two stations on a given date."""
    return f"Found 1 train from {from_station} to {to_station} on {date}: Mumbai Rajdhani (12951), 16:55 departure."
