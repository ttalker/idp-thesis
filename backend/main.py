from database import get_db
from fastapi import Depends, FastAPI
from models import Service
from sqlalchemy import select
from sqlalchemy.orm import Session

app = FastAPI(title="IDP Backend", version="0.1.0")


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/services")
def list_services(db: Session = Depends(get_db)):
    services = db.execute(select(Service)).scalars().all()
    return services
