from pydantic import BaseModel
from typing import Optional, List

class OperatorBase(BaseModel):
    name: str
    is_active: bool = True
    load_limit: int = 10

class OperatorCreate(OperatorBase):
    pass

class OperatorResponse(OperatorBase):
    id: int
    current_load: int

    class Config:
        orm_mode = True

class SourceBase(BaseModel):
    name: str

class SourceCreate(SourceBase):
    pass

class SourceResponse(SourceBase):
    id: int

    class Config:
        orm_mode = True

class LeadBase(BaseModel):
    external_id: str
    name: Optional[str] = None

class LeadResponse(LeadBase):
    id: int

    class Config:
        orm_mode = True

class ContactBase(BaseModel):
    external_id: str
    source_id: int
    message: Optional[str] = None

class ContactResponse(BaseModel):
    id: int
    lead: LeadResponse
    source: SourceResponse
    operators: Optional[OperatorResponse] = None

    class Config:
        orm_mode = True