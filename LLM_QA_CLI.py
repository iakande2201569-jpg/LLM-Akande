import os
import string
import google.generativeai as genai

# --- CONFIGURATION ---
# Your specific API Key
API_KEY = "AIzaSyAnPTzR78dxxoAqqNHttf-qDEwYt7bBPbs"

def configure_genai():
    """Configures the Gemini API."""
    if not API_KEY or API_KEY == "YOUR_GEMINI_API_KEY":
        print("Error: Invalid API Key configuration.")
        return False
    genai.configure(api_key=API_KEY)
    return True

def preprocess_text(text):
    """
    Performs basic preprocessing:
    1. Lowercasing
    2. Punctuation removal
    3. Tokenization (splitting into words)
    Returns: Tuple (processed_string, tokens_list)
    """
    # 1. Lowercasing
    text_lower = text.lower()
    
    # 2. Punctuation removal
    # Creates a translation table that maps every punctuation character to None
    translator = str.maketrans('', '', string.punctuation)
    text_clean = text_lower.translate(translator)
    
    # 3. Tokenization
    tokens = text_clean.split()
    
    return text_clean, tokens

def get_gemini_response(prompt):
    """Sends the prompt to Gemini and returns the text response."""
    try:
        # Using gemini-1.5-flash as it is fast and cost-effective
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"An error occurred while contacting Gemini: {e}"

def main():
    print("--- LLM Q&A CLI Application ---")
    if not configure_genai():
        return

    while True:
        print("\nPlease enter your question (or type 'exit' to quit):")
        user_input = input("> ")
        
        if user_input.lower() in ['exit', 'quit']:
            print("Exiting application. Goodbye!")
            break
        
        if not user_input.strip():
            print("Please enter a valid question.")
            continue

        # Preprocessing steps
        processed_text, tokens = preprocess_text(user_input)
        
        print(f"\n[System] Processing...")
        print(f"[Debug] Cleaned Text: {processed_text}")
        print(f"[Debug] Tokens: {tokens}")
        
        # Sending to LLM
        print("[System] Sending to Gemini API...")
        answer = get_gemini_response(user_input)
        
        print("\n" + "="*40)
        print("FINAL ANSWER:")
        print("="*40)
        print(answer)
        print("="*40)

if __name__ == "__main__":
    main()