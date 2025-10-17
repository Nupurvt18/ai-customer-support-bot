# AI Customer Support Bot 🤖

## Description
This project is an AI-powered customer support chatbot built with Python and FastAPI. It simulates customer interactions by answering questions using Google's Gemini LLM and can escalate conversations to a human agent based on keywords. The bot maintains conversation history and provides a simple web-based chat interface.

---

## Features
* **REST API Backend:** Built with FastAPI to handle chat requests.
* **LLM Integration:** Connects to the Google Gemini API to generate intelligent, human-like responses.
* **Session Management:** Uses an SQLite database with SQLAlchemy to track and store conversation history for each unique session.
* **Keyword-Based Escalation:** Identifies keywords (e.g., "human," "agent") to simulate transferring the chat to a human operator.
* **Web Interface:** A clean, user-friendly frontend built with HTML, CSS, and JavaScript.

---

## Technology Stack
* **Backend:** Python, FastAPI
* **Database:** SQLite, SQLAlchemy
* **AI:** Google Gemini Pro API
* **Frontend:** HTML, CSS, JavaScript

---

## Setup and Installation
Follow these steps to run the project locally:

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/ai-customer-support-bot.git](https://github.com/Nupurvt18/ai-customer-support-bot.git)
    cd ai-customer-support-bot
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # Create the environment
    python -m venv venv

    # Activate on Windows
    .\venv\Scripts\Activate.ps1
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up your API Key:**
    * Create a file named `.env` in the main project folder.
    * Add your Google AI API key to it:
    ```
    GOOGLE_API_KEY="YOUR_API_KEY_HERE"
    ```

---

## Running the Application
1.  **Start the backend server:**
    ```bash
    uvicorn app.main:app --reload
    ```
    The server will be running at `http://127.0.0.1:8000`.

2.  **Launch the frontend:**
    * Navigate to the `templates` folder in your file explorer.
    * Double-click the `index.html` file to open it in your browser.

---

## LLM Prompt Design
The following prompt is used to instruct the LLM on its role and how to respond to user queries:

> You are a helpful customer support agent. A customer said: '{message}'. Respond helpfully and concisely.