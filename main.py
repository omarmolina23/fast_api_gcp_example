from fastapi import FastAPI
from google.cloud import firestore

app = FastAPI()

# Inicializar cliente Firestore
db = firestore.Client()

@app.get("/")
def read_root():
    return {"message": "Hola desde FastAPI en GCP!"}

@app.post("/add")
def add_item(name: str):
    doc_ref = db.collection("items").document()
    doc_ref.set({"name": name})
    return {"id": doc_ref.id, "name": name}

@app.get("/items")
def get_items():
    items_ref = db.collection("items")
    docs = items_ref.stream()
    return [{"id": doc.id, **doc.to_dict()} for doc in docs]
