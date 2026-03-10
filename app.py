from flask import Flask, render_template, request, jsonify, redirect, url_for
import os
from dotenv import load_dotenv
from utils import extract_text_from_file
from gemini_service import analyze_document_content, chat_with_document_context

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dev-secret-key-2025'
app.config['UPLOAD_FOLDER'] = 'uploads'

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    if file:
        # Extract text using utils
        text = extract_text_from_file(file)
        if not text:
            return jsonify({"error": "Could not extract text. Please ensure the file is a valid PDF, DOCX, or TXT."}), 400
        
        # Analyze using Gemini
        analysis_result = analyze_document_content(text)
        
        if not analysis_result:
            return jsonify({"error": "AI Analysis failed. Please try again."}), 500

        # Store in session (Note: For production, use Redis or DB. Cookie session has size limits)
        # We will truncate text in session if needed or just store the analysis.
        # For this demo, we store the full text in a global mock-db or just risky-session.
        # Let's use a simple global dict for this single-instance demo to avoid cookie overflow.
        session_id = os.urandom(8).hex()
        import collections
        if not hasattr(app, 'doc_store'):
            app.doc_store = {}
        
        app.doc_store[session_id] = {
            "text": text,
            "analysis": analysis_result,
            "filename": file.filename
        }
        
        return jsonify({"redirect": url_for('analyze', session_id=session_id)})

    return jsonify({"error": "Unknown error"}), 500

@app.route('/analyze')
def analyze():
    session_id = request.args.get('session_id')
    if not session_id or not hasattr(app, 'doc_store') or session_id not in app.doc_store:
        return redirect(url_for('dashboard'))
    
    data = app.doc_store[session_id]
    return render_template('analyze.html', analysis=data['analysis'], filename=data['filename'], session_id=session_id)

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/signup')
def signup():
    return render_template('signup.html')

@app.route('/chat_api', methods=['POST'])
def chat_api():
    data = request.json
    user_message = data.get('message')
    session_id = data.get('session_id')
    
    if not session_id or not hasattr(app, 'doc_store') or session_id not in app.doc_store:
        return jsonify({"response": "Error: Session expired or document not found."})
        
    doc_text = app.doc_store[session_id]['text']
    
    response_text = chat_with_document_context(doc_text, user_message)
    return jsonify({"response": response_text})

if __name__ == '__main__':
    app.run(debug=True)
