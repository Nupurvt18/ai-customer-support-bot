import datetime
from sqlalchemy import create_engine, Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship, sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# The Base class is a factory for creating our table models
Base = declarative_base()

class Session(Base):
    __tablename__ = 'sessions'

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, unique=True, index=True)
    start_time = Column(DateTime, default=datetime.datetime.utcnow)
    
    # This creates a 'messages' attribute on Session objects,
    # so you can access session.messages to get a list of all messages for that session.
    messages = relationship("Message", back_populates="session")

class Message(Base):
    __tablename__ = 'messages'

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, ForeignKey('sessions.session_id'))
    sender = Column(String)  # Will be 'user' or 'bot'
    text = Column(String)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

    # This creates a 'session' attribute on Message objects,
    # so you can access message.session to get the Session object it belongs to.
    session = relationship("Session", back_populates="messages")