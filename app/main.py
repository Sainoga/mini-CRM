from fastapi import FastAPI
from app.database import engine, Base
from app.routers import operators, sources, contacts

Base.metadata.create_all(bind=engine)

app = FastAPI()(title='Mini CRM', version='1.0')

app.include_router(operators.router, prefix='/api/operators', tags=['operators'])
app.include_router(contacts.router, prefix='/api/contacts', tags=['contacts'])
app.include_router(sources.router, prefix='/api/sources', tags=['sources'])
