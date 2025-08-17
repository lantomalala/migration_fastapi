from fastapi import APIRouter

# Créer un router
router = APIRouter()

# Route de test
@router.get("/test")
def test_route():
    return {"message": "Nouvelle route depuis test.py 🎉"}
