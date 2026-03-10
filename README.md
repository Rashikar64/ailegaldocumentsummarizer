# LexiMind AI - Legal Document Summarizer

## Overview
LexiMind AI is a next-generation legal document analysis tool that uses AI to simplify complex contracts, highlight risks, and provide conversational assistance. Built with a "2025" futuristic aesthetic, it features a glassmorphism design system and fluid animations.

## Setup Instructions

1.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the Application**
    ```bash
    python app.py
    ```

3.  **Access the App**
    Open your browser and navigate to `http://127.0.0.1:5000`

## Features Implemented
-   **Modern UI/UX**: Fully responsive, dark-mode first design with glassmorphism.
-   **Dashboard**: Drag-and-drop file upload interface.
-   **Analysis View**: Mockup of the summary, risk detection, and document navigation.
-   **AI Chat Interface**: fully styled chat widget ready for backend integration.

## Future Integration (Gemini AI)
-   The `gemini_service.py` (to be created) will handle the OCR and summarization logic.
-   The `/chat_api` route in `app.py` is ready to be connected to the Gemini API.
