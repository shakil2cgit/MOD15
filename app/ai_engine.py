import time
import logging

def generate_response(query: str) -> str:
    """
    A mock function to simulate an AI model generating a response.
    """
    logging.info(f"Generating new AI response for query: '{query}'")
    time.sleep(1)  # Simulate a delay as if calling a real AI service
    return f"AI response to: {query}"