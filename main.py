import uvicorn
from fastapi import FastAPI, Depends, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
import database, models

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
def home(request: Request, db: Session = Depends(database.get_db)):
    events = db.query(models.Event).all()
    return templates.TemplateResponse(
        request=request, 
        name="index.html", 
        context={"events": events}
    )

@app.get("/event/{event_id}", response_class=HTMLResponse)
def get_event(event_id: int, request: Request, db: Session = Depends(database.get_db)):
    event = db.query(models.Event).filter(models.Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Подію не знайдено")
    return templates.TemplateResponse(
        request=request, 
        name="event_detail.html", 
        context={"event": event}
    )

@app.post("/add")
def add(title: str = Form(...), when: str = Form(...), desc: str = Form(...), db: Session = Depends(database.get_db)):
    new_event = models.Event(title=title, when_happened=when, description=desc)
    db.add(new_event)
    db.commit()
    return RedirectResponse(url="/", status_code=303)

@app.post("/delete/{event_id}")
def delete(event_id: int, db: Session = Depends(database.get_db)):
    event = db.query(models.Event).filter(models.Event.id == event_id).first()
    if event:
        db.delete(event)
        db.commit()
    return RedirectResponse(url="/", status_code=303)

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
