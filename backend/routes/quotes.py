from fastapi import APIRouter
import random
from utils.file_manager import read_json

router = APIRouter()

QUOTES_FILE = "data/quotes.json"

@router.get("/random")
def get_random_quote():
    quotes = read_json(QUOTES_FILE)
    if not quotes:
        return {"quote": "No quotes available"}
    return {"quote": random.choice(quotes)}