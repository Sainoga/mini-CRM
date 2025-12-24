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

class Source(Base):
    __tablename__ = 'sources'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)

    operators = relationship('Operator', secondary=operator_source, back_populates='sources')
    contacts = relationship('Contact', back_populates='source')

class Lead(Base):
    __tablename__ = 'leads'

    id = Column(Integer, primary_key=True, index=True)
    external_id = Column(String, unique=True, nullable=False)
    name = Column(String)

    contacts = relationship('Contact', back_populates='lead')

class Contact(Base):
    __tablename__ = 'contacts'

    id = Column(Integer, primary_key=True, index=True)
    lead_id = Column(Integer, ForeignKey('leads.id'))
    source_id = Column(Integer, ForeignKey('sources.id'))
    operator_id = Column(Integer, ForeignKey('operators.id'), nullable=True)
    message = Column(String)

    lead = relationship('Lead', back_populates='contacts')
    source = relationship('Source', back_populates='contacts')
    operator = relationship('Operator', back_populates='contacts')