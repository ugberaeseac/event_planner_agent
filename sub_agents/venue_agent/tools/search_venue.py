import os
import json
from dotenv import load_dotenv


load_dotenv()


def search_venue(location: str, max_price: int | None = None) => dict:
    """


    """
    with open('data/places.json') as f:
        places = json.load(f)