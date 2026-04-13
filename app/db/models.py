from sqlalchemy import (
    Column, Integer, String, Float, Boolean, ForeignKey, Text
)
from sqlalchemy.orm import relationship, declarative_base
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

# Users table
class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(Text)
    first_name = Column(Text)
    last_name = Column(Text)
    auth_date = Column(Float, nullable=False)
    
    # Relationship to sessions
    sessions = relationship("Session", back_populates="user")

# Sessions table
class Session(Base):
    __tablename__ = 'sessions'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    uuid = Column(String, nullable=False)
    created_at = Column(Float, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    device = Column(Text, nullable=True)
    
    # Relationship to user
    user = relationship("User", back_populates="sessions")

# Servers table
class Server(Base):
    __tablename__ = 'servers'
    id = Column(Integer, primary_key=True, autoincrement=True)
    host = Column(String, nullable=False)
    port = Column(Integer, nullable=False)
    name = Column(String, nullable=False)
    # Add more fields as needed
