from fastapi import FastAPI, HTTPException
import joblib
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, Integer, String, select
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

app = FastAPI(title="Support Ticket Classifier")

app.add_middleware(
    CORSMiddleware,
    allow_origins= ["*"],
    allow_methods = ["*"],
    allow_headers = ["*"]
)

model = joblib.load("support_ticket_classifier.pkl")
le = joblib.load("label_encoder.pkl")


DATABASE_URL = "sqlite:///./tickets.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread":False})
SessionLocal = sessionmaker(autocommit=False ,autoflush=False, bind= engine)
Base = declarative_base()

class TicketDB(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index= True)
    message= Column(String)
    category = Column(String)

Base.metadata.create_all(bind=engine)



class Ticket(BaseModel):
    message:str

@app.get('/')
def home():
    return{
        "message":"The server is runing!"
    }

@app.post('/predict')
def predict(ticket:Ticket):
    prediction =model.predict([ticket.message])

    category = le.inverse_transform(prediction)[0]

    category = str(category)

    db = SessionLocal()
    new_ticket = TicketDB(
        message = ticket.message,
        category = category
    )

    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)
    db.close()

    return{
        "id": new_ticket.id,
        "message":ticket.message,
        "category": category
    }

@app.get("/tickets")
def get_all_tickets():
    db = SessionLocal()
    tickets = db.query(TicketDB).all()
    db.close()
    return tickets

@app.get("/tickets/{ticket_id}")
def get_one_ticket(ticket_id: int):
    db = SessionLocal()
    ticket = db.query(TicketDB).filter(TicketDB.id == ticket_id).first()
    db.close()
    if ticket is None :
        raise HTTPException(status_code= 404, detail = "Tickect not found")
    return ticket


@app.get("/health")
def health():
    return{"status": "health"}