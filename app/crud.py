import operator

from _pytest._code import source
from sqlalchemy.orm import Session
from app import models, schemas
import random

def get_or_create_lead(db: Session,external_id: str, name: str = None):
    lead = db.query(models.Lead).filter(models.Lead.external_id == external_id).first()
    if not lead:
        lead = models.Lead(external_id=external_id, name=name)
        db.add(lead)
        db.commit()
        db.refresh(lead)
    return lead

def assign_operator(db: Session, source_id: int):
    source = db.query(models.Source).filter(models.Source.id == source_id).first()
    if not source:
        return None

    available_operators = []
    weights = []

    for op in source.operators:
        if op.is_active and op.current_load < op.load_limit:
            weight = db.execute(
                f"SELECT weight FROM operator_source WHERE operator_id={op.id} AND source_id={source_id}"
            ).fetchone()
            if weight:
                available_operators.append(op)
                weights.append(weight[0])

        if not available_operators:
            return None

        chosen = random.choice(available_operators, weights=weights, k=1)[0]
        chosen.current_load += 1
        db.commit()
        return chosen

def create_contact(db: Session, contact: schemas.ContactBase):
    lead = get_or_create_lead(db, contact.external_id)
    operator = assign_operator(db, contact.source_id)

    new_contact = models.Contact(
        lead_id=lead.id,
        source_id=contact.source_id,
        operator_id=operator.id if operator else None,
        message=contact.message
    )
    db.add(new_contact)
    db.commit()
    db.refresh(new_contact)
    return new_contact