from fastapi import FastAPI
from database import create_tables
from routes import users, pets

create_tables()

app = FastAPI(title="Pet Adoption API")

app.include_router(users.router)
app.include_router(pets.router)

@app.get("/")
def root():
    return {"message": "Welcome to Pet Adoption API"}
