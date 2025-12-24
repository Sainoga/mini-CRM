from fastapi import APIRouter
from geventhttpclient import Session

router = APIRouter()

@router.post('/', response_model=schemas.ContactResponse)
def create_contact(contact: schemas.ContactBase, db: Session = Depends()):
    return crud.create_contact(db, contact)
