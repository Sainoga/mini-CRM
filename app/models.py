from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Table
from sqlalchemy.orm import relationship
from app.database import Base

operator_source = Table(
    'operator_source',
    Base.metadata,
    Column('operator_id', ForeignKey('operators.id')),
    Column('source_id', ForeignKey('sources.id')),
    Column('weight', Integer, default=1)
)
