
import os
import datetime
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from docx import Document

# --- Database Setup ---
DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class MetricDB(Base):
    __tablename__ = "metrics"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    superset_dashboard_id = Column(String)
    threshold = Column(Float)

class AlertDB(Base):
    __tablename__ = "alerts"
    id = Column(Integer, primary_key=True, index=True)
    metric_id = Column(Integer)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    details = Column(Text)
    severity = Column(String)

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Pydantic Models ---
class MetricCreate(BaseModel):
    name: str
    description: str
    superset_dashboard_id: str
    threshold: float

class Metric(MetricCreate):
    id: int

    class Config:
        from_attributes = True

class Alert(BaseModel):
    id: int
    metric_id: int
    timestamp: datetime.datetime
    details: str
    severity: str

    class Config:
        from_attributes = True

# --- FastAPI App ---
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Dummy Functions for External Services ---
def get_dummy_superset_data(dashboard_id: str):
    """Returns dummy data simulating a Superset API call."""
    print(f"Fetching dummy data for dashboard: {dashboard_id}")
    # Simulate a metric that drops
    return {"timestamp": datetime.datetime.utcnow(), "value": 80}

def send_dummy_lark_notification(metric_name: str, drop_percentage: float, jira_ticket: str):
    """Simulates sending a notification to Lark."""
    message = f"🚨 Critical Alert: Metric '{metric_name}' has dropped by {drop_percentage:.2f}%. Jira ticket created: {jira_ticket}"
    print(f"--- LARK NOTIFICATION --- \n{message}\n-----------------------")

def create_dummy_jira_ticket(metric_name: str, details: str):
    """Simulates creating a Jira ticket."""
    ticket_id = f"PROD-123"
    print(f"--- JIRA TICKET CREATED --- \nTicket: {ticket_id}\nDetails: {details}\n---------------------------")
    return ticket_id

def create_dummy_word_document(ticket_id: str, details: str):
    """Creates a dummy Word document."""
    document = Document()
    document.add_heading(f"Ticket Details: {ticket_id}", 0)
    document.add_paragraph(details)
    file_path = f"{ticket_id}.docx"
    document.save(file_path)
    print(f"--- WORD DOCUMENT CREATED --- \nPath: {file_path}\n---------------------------")
    return file_path

# --- API Endpoints ---
@app.get("/api/metrics", response_model=list[Metric])
def get_metrics(db: Session = Depends(get_db)):
    return db.query(MetricDB).all()

@app.post("/api/metrics", response_model=Metric)
def create_metric(metric: MetricCreate, db: Session = Depends(get_db)):
    db_metric = MetricDB(**metric.dict())
    db.add(db_metric)
    db.commit()
    db.refresh(db_metric)
    return db_metric

@app.put("/api/metrics/{metric_id}", response_model=Metric)
def update_metric(metric_id: int, metric: MetricCreate, db: Session = Depends(get_db)):
    db_metric = db.query(MetricDB).filter(MetricDB.id == metric_id).first()
    if not db_metric:
        raise HTTPException(status_code=404, detail="Metric not found")
    for key, value in metric.dict().items():
        setattr(db_metric, key, value)
    db.commit()
    db.refresh(db_metric)
    return db_metric

@app.delete("/api/metrics/{metric_id}")
def delete_metric(metric_id: int, db: Session = Depends(get_db)):
    db_metric = db.query(MetricDB).filter(MetricDB.id == metric_id).first()
    if not db_metric:
        raise HTTPException(status_code=404, detail="Metric not found")
    db.delete(db_metric)
    db.commit()
    return {"message": "Metric deleted successfully"}

@app.get("/api/alerts", response_model=list[Alert])
def get_alerts(db: Session = Depends(get_db)):
    return db.query(AlertDB).all()

@app.post("/api/check/{metric_id}")
def check_metric(metric_id: int, db: Session = Depends(get_db)):
    db_metric = db.query(MetricDB).filter(MetricDB.id == metric_id).first()
    if not db_metric:
        raise HTTPException(status_code=404, detail="Metric not found")

    # Simulate previous value (in a real app, you'd store and retrieve this)
    previous_value = 100
    current_data = get_dummy_superset_data(db_metric.superset_dashboard_id)
    current_value = current_data["value"]

    drop_percentage = ((previous_value - current_value) / previous_value) * 100

    if drop_percentage > db_metric.threshold:
        severity = "Critical" if drop_percentage > 20 else "Warning"
        details = f"Metric '{db_metric.name}' dropped by {drop_percentage:.2f}% from {previous_value} to {current_value}."

        # Create alert in DB
        db_alert = AlertDB(metric_id=db_metric.id, details=details, severity=severity)
        db.add(db_alert)
        db.commit()
        db.refresh(db_alert)

        # External actions
        jira_ticket = create_dummy_jira_ticket(db_metric.name, details)
        send_dummy_lark_notification(db_metric.name, drop_percentage, jira_ticket)
        create_dummy_word_document(jira_ticket, details)

        return {"status": "alert_triggered", "alert": db_alert}

    return {"status": "ok", "details": "No significant drop detected."}
