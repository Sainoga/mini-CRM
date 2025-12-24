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

class Operator(Base):
    __tablename__ = 'operators'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    load_limit = Column(Integer, default=10)
    current_load = Column(Integer, default=0)

    sources = relationship('Source', secondary=operator_source, back_populates='operators')

