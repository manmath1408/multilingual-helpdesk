

from pathlib import Path

from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse

from app.database import Base, engine, SessionLocal
from app.models import Ticket

# First create the FastAPI application
app = FastAPI(title="Multilingual Helpdesk")

# Then configure templates
BASE_DIR = Path(__file__).resolve().parent.parent

templates = Jinja2Templates(
    directory=str(BASE_DIR / "templates")
)

# Create database tables
Base.metadata.create_all(bind=engine)


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


@app.post("/submit-ticket")
def submit_ticket(
    customer_name: str = Form(...),
    customer_email: str = Form(...),
    message: str = Form(...)
):
    db = SessionLocal()

    try:
        new_ticket = Ticket(
            customer_name=customer_name,
            customer_email=customer_email,
            message=message
        )

        db.add(new_ticket)
        db.commit()

        return RedirectResponse(
            url="/",
            status_code=303
        )

    finally:
        db.close()


# Agent dashboard
@app.get("/dashboard")
def dashboard(request: Request):
    db = SessionLocal()

    try:
        tickets = (
            db.query(Ticket)
            .order_by(Ticket.id.desc())
            .all()
        )

        total_tickets = len(tickets)

        open_tickets = sum(
            1 for ticket in tickets
            if ticket.status == "Open"
        )

        return templates.TemplateResponse(
            request=request,
            name="dashboard.html",
            context={
                "tickets": tickets,
                "total_tickets": total_tickets,
                "open_tickets": open_tickets
            }
        )

    finally:
        db.close()
