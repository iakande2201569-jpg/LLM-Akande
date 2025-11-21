import os
import string
from flask import Flask, render_template, request
import google.generativeai as genai

app = Flask(__name__)

# --- CONFIGURATION ---
# Use environment variable for Render/Deployment, fallback to hardcoded for local testing
API_KEY = os.getenv("GEMINI_API_KEY", "AIzaSyAnPTzR78dxxoAqqNHttf-qDEwYt7bBPbs")
genai.configure(api_key=API_KEY)

def preprocess_text(text):
    """
    Same preprocessing logic as CLI: Lowercase, strip punctuation, tokenize.
    """
    if not text:
        return "", []
    
    text_lower = text.lower()
    translator = str.maketrans('', '', string.punctuation)
    text_clean = text_lower.translate(translator)
    tokens = text_clean.split()
    
    return text_clean, tokens

def get_gemini_response(prompt):
    """Fetches response from Gemini API."""
    try:
        # Using gemini-1.5-flash as it is fast and cost-effective
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

@app.route('/', methods=['GET', 'POST'])
def index():
    answer = None
    original_question = None
    processed_question = None
    tokens = None

    if request.method == 'POST':
        original_question = request.form.get('question')
        
        if original_question:
            # 1. Preprocess
            processed_question, tokens = preprocess_text(original_question)
            
            # 2. Call API
            answer = get_gemini_response(original_question)

    return render_template(
        'index.html', 
        answer=answer, 
        original_question=original_question,
        processed_question=processed_question,
        tokens=tokens
    )

if __name__ == '__main__':
    # Run on port 5000 for local development
    app.run(debug=True)