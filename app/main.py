from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware # <--- ADD THIS LINE
from pydantic import BaseModel
# ... other imports
from app import llm_services
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
import uuid

# Import the database components we created
from app import models, database

# Call the function to create the database file and tables on startup
database.create_db_and_tables()

# Create the FastAPI application object
app = FastAPI()
# ADD THIS ENTIRE BLOCK
origins = [
    "http://localhost",
    "http://localhost:8080",
    "null",
    "http://127.0.0.1:5500",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Pydantic model for user messages
class UserMessage(BaseModel):
    text: str

# Dependency to get a database session for each request
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 1. Endpoint to start a new chat session
@app.post("/chat/start")
def start_chat(db: Session = Depends(get_db)):
    """
    Starts a new chat session, saves it to the database,
    and returns the unique session ID.
    """
    new_session_id = str(uuid.uuid4())
    db_session = models.Session(session_id=new_session_id)
    db.add(db_session)
    db.commit()
    db.refresh(db_session)
    return {"session_id": new_session_id, "message": "Session started and stored in DB."}

# 2. Endpoint to send a message within a session (UPDATED with Escalation)
@app.post("/chat/{session_id}/message")
def post_message(session_id: str, message: UserMessage, db: Session = Depends(get_db)):
    """
    Receives a message, checks for escalation keywords, gets an LLM response, 
    and saves both to the database.
    """
    db_session = db.query(models.Session).filter(models.Session.session_id == session_id).first()
    if not db_session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    # 1. Save the user's message to the database
    user_db_message = models.Message(session_id=session_id, sender="user", text=message.text)
    db.add(user_db_message)
    
    # --- Escalation Logic Start ---
    
    escalation_keywords = ["human", "agent", "speak to someone", "help"]
    user_text_lower = message.text.lower()
    
    bot_response_text = ""

    # Check if any keyword is in the user's message
    if any(keyword in user_text_lower for keyword in escalation_keywords):
        bot_response_text = "I understand you'd like to speak with a human agent. I am transferring you now."
    else:
        # If no keyword, proceed to call the LLM as before
        history = db.query(models.Message).filter(models.Message.session_id == session_id).order_by(models.Message.timestamp).all()
        bot_response_text = llm_services.get_llm_response(message.text, history)
        
    # --- Escalation Logic End ---
    
    # 3. Save the bot's final response to the database
    bot_db_message = models.Message(session_id=session_id, sender="bot", text=bot_response_text)
    db.add(bot_db_message)
    
    db.commit()
    
    return {
        "user_message": message.text,
        "bot_response": bot_response_text
    }

# 3. Endpoint to get the conversation history for a session
@app.get("/chat/{session_id}/history")
def get_history(session_id: str, db: Session = Depends(get_db)):
    """
    Retrieves the full chat history for a session from the database.
    """
    # Query the database for all messages in this session, ordered by time
    history = db.query(models.Message).filter(models.Message.session_id == session_id).order_by(models.Message.timestamp).all()
    
    if not history:
        # Check if the session itself exists but is just empty
        db_session = db.query(models.Session).filter(models.Session.session_id == session_id).first()
        if not db_session:
            raise HTTPException(status_code=404, detail="Session not found")
    
    return {
        "session_id": session_id,
        "history": [{"sender": msg.sender, "text": msg.text, "timestamp": msg.timestamp} for msg in history]
    }