
from pathlib import Path

from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse

from app.database import Base, engine, SessionLocal
from app.models import Ticket
from app.services.ticket_processor import process_ticket
from app.services.reply_generator import generate_reply

app = FastAPI(title="Multilingual Helpdesk")

BASE_DIR = Path(__file__).resolve().parent.parent

templates = Jinja2Templates(
    directory=str(BASE_DIR / "templates")
)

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
    customer_name: str = Form(..., min_length=2, max_length=100),
    customer_email: str = Form(..., min_length=5, max_length=150),
    message: str = Form(..., min_length=5, max_length=5000)

):
    db = SessionLocal()

    try:
        results = process_ticket(message)

        suggested_reply = generate_reply(
            results["language"],
            results["category"]
        )

        new_ticket = Ticket(
            customer_name=customer_name,
            customer_email=customer_email,
            message=message,
            language=results["language"],
            category=results["category"],
            priority=results["priority"],
            assigned_team=results["assigned_team"],
            suggested_reply=suggested_reply,
            status="Open"
        )

        db.add(new_ticket)
        db.commit()

        return RedirectResponse(
            url="/dashboard",
            status_code=303
        )

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


@app.post("/update-reply")
def update_reply(
    ticket_id: int = Form(...),
    agent_reply: str = Form(..., min_length=1, max_length=5000)
):
    db = SessionLocal()

    try:
        ticket = db.query(Ticket).filter(
            Ticket.id == ticket_id
        ).first()

        if ticket:
            ticket.suggested_reply = agent_reply
            db.commit()

        return RedirectResponse(
            url="/dashboard",
            status_code=303
        )

    finally:
        db.close()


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
