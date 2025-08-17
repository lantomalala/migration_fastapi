from fastapi import FastAPI
from router.test import router as test_router
# Créer l'application FastAPI
app = FastAPI()

# Route d'accueil
@app.get("/")
def read_root():
    return {"message": "Bienvenue sur mon premier projet FastAPI 🎉"}

app.include_router(test_router)

# Route avec paramètre
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "query": q}
