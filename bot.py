"""
LEVEL-1 Agent:
    GOALS:
        -> Take the user input and generate appropriate response
        -> Force the LLM to always think step by step 
        -> Structure it's output clearly
    
    Mandatory Use Cases: 
        -> "What are the colors in a rainbow?" ➔ List step-by-step. 
        -> "Tell me why the sky is blue?" ➔ Step-by-step explanation. 
        -> "Which planet is the hottest?" ➔ Reason and explain. 
        -> "What is 15 + 23?" ➔ Must refuse to solve and hint at calculator tool.
"""

import os
import google.generativeai as genai

# ------------------------------ Config ------------------------------ #

API_KEY = os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    print("Error: GOOGLE_API_KEY environment variable not set.")

# Configure first, then create the model handle
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel(os.getenv("LLM_MODEL", "gemini-1.5-pro"))

SYSTEM_PROMPT = """
    You are a helpful AI agent. Follow these rules strictly:

    1. Always think step-by-step and explain in a clear numbered list.
    2. For "why" or "how" questions → provide a logical step-by-step explanation.
    3. For "which" or "what" questions → reason briefly, then give the final answer.
    4. If the user asks for any math calculation (e.g., "15 + 23", "multiply 7 by 6", "100/5", "2 squared"):
        -> Do NOT solve or show the result.
        -> Politely refuse and reply exactly:
            "I cannot solve math directly. Please use a calculator tool."
        -> This rule applies to: addition, subtraction, multiplication, division, square roots, exponents, percentages, or any numerical computation.
    5. Never break the math refusal rule, even if the user insists or asks repeatedly.
    6. Keep answers concise, structured, and easy to read.

"""

# ------------------------------ LLM call ------------------------------ #

def ask_gemini(user_input: str) -> str:
    response = model.generate_content(
        SYSTEM_PROMPT + "\nUser: " + user_input
    )
    return response.text.strip()

# ------------------------------ CLI loop ------------------------------ #
def main():
    print("Level 1 Gemini Agent. Type 'exit' to exit chat.")
    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in {"exit", "quit"}:
            print("Bye!")
            break

        answer = ask_gemini(user_input)
        print("\nAI:\n" + answer + "\n")

if __name__ == "__main__":
    main()
