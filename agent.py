from datetime import datetime

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv() #Reads the GEMINI_API_KEY from the .env file and sets it as an environment variable

client = genai.Client()


def get_current_time() -> str:
    """Returns the current date and time on this computer."""
    print("  [tool] get_current_time")
    return datetime.now().strftime("%Y-%m-%d %H:%M")

def calculate(a: float, b: float, operation: str) -> float:
    """Does math with two numbers. Supported operations are: add, subtract, multiply, divide."""
    print(f"  [tool] calculate {a} {operation} {b}")
    if operation == "add":
        return str(a + b)
    if operation == "substract":
        return str(a - b)
    if operation == "multiply":
        return str(a * b)
    if operation == "divide":
        return str(a / b) if b != 0 else "Cannot divide by zero"
    return "Unknown operation."

chat = client.chats.create(
    model="gemini-3.8-flash",
    config=types.GenerateContentConfig(system_instruction="You are a helpful assistant. Use your tools when needed.", tools=[get_current_time, calculate],),
)

print("Agent ready. Type 'exit' to quit.")
while True:
    user_input = input("You: ").strip()
    if user_input.lower() == "exit":
        break
    if not user_input:
        continue
    try:
        response = chat.send_message(user_input)
        print("Agent:", response.text)
    except Exception as error:
        print("Something went wrong:", error)