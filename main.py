from fastapi import Depends, FastAPI
from database import SessionLocal, engine
from models import Base
from models import Contact
from sqlalchemy.orm import Session
from schemas import IdentifyRequest, IdentifyResponse

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/identify", response_model=IdentifyResponse)
def identify_contact(request: IdentifyRequest, db: Session = Depends(get_db)):
    excont = db.query(Contact).filter(
        (Contact.email == request.email) | (Contact.phno == request.phno)
    ).all()

    if not excont:
        new_cont = Contact(
            email=request.email,
            phno=request.phno,
            linkPrec="primary",
        )

        db.add(new_cont)
        db.commit()
        db.refresh(new_cont)

        return {
            "contact": {
                "primContId": new_cont.id,
                "emails": [new_cont.email] if new_cont.email else [],
                "phno": [new_cont.phno] if new_cont.phno else [],
                "secContIds": [],
            }
        }

    primary = None
    for contact in excont:
        if contact.linkPrec == "primary":
            if primary is None or contact.createdAt < primary.createdAt:
                primary = contact

    if primary is None:
        primary = excont[0]

    return {
        "contact": {
            "primContId": primary.id,
            "emails": list({c.email for c in excont if c.email}),
            "phno": list({c.phno for c in excont if c.phno}),
            "secContIds": [c.id for c in excont if c.id != primary.id],
        }
    }