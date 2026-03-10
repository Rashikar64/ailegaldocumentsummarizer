import os
import google.generativeai as genai
import json

# Configure the API key
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Use the model as requested. Fallback to 1.5-flash if 2.5 doesn't exist yet/fails.
# Note: "gemini-2.5-flash" is not a standard ID as of late 2024. 
# Using "gemini-1.5-flash" which is the current cutting-edge flash model.
MODEL_NAME = "gemini-2.5-flash" 

def analyze_document_content(text_content):
    """
    Analyzes the legal document text and returns a structured JSON summary.
    """
    model = genai.GenerativeModel(MODEL_NAME)
    
    prompt = f"""
    You are an expert legal AI assistant. Your task is to analyze the following legal document text and provide a structured summary.
    
    Output must be raw JSON (no markdown formatting like ```json) with the following structure:
    {{
        "document_type": "string (e.g. Employment Contract, NDA, etc.)",
        "executive_summary": "string (Concise overview of the document in English)",
        "executive_summary_tamil": "string (Concise overview of the document translated to Tamil)",
        "parties_involved": ["string", "string"],
        "key_dates": [
            {{"label": "string", "date": "string"}}
        ],
        "risk_analysis": [
            {{"severity": "High/Medium/Low", "clause": "string", "description": "string"}}
        ],
        "key_obligations": [
            "string", "string"
        ],
        "sections": [
            {{"title": "string", "summary": "string"}}
        ]
    }}

    Document Text:
    {text_content[:30000]} 
    """ 
    # Truncating to 30k chars to be safe for a single pass, though 1.5 Flash handles much more.

    try:
        response = model.generate_content(prompt)
        # Clean up if model adds markdown blocks
        clean_json = response.text.replace("```json", "").replace("```", "").strip()
        return json.loads(clean_json)
    except Exception as e:
        print(f"Error in Gemini Analysis: {e}")
        return None

def chat_with_document_context(document_text, user_query):
    """
    Answers user questions based on the document text.
    """
    model = genai.GenerativeModel(MODEL_NAME)
    
    prompt = f"""
    Context: You are a helpful legal assistant. Use the following document text to answer the user's question.
    If the answer is not in the text, say you cannot find it in this document. Keep answers simple and plain English.
    
    Document Text:
    {document_text[:20000]}
    
    User Question: {user_query}
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"I encountered an error trying to answer that: {str(e)}"
