import json
from pathlib import Path
from library import Library
from models.book import Book
from models.movie import Movie
from models.video_game import Game

BASE_PATH = Path("data")/"library.json"

TYPE_MAP = {
    "book": Book,
    "movie": Movie,
    "game": Game, 
}

def save_library(media_library: Library, filepath: Path = BASE_PATH) -> None:
    filepath.parent.mkdir(parents=True, exist_ok=True)
    
    items_as_dicts = [item.to_dict() for item in media_library.library_list]
    with filepath.open("w", encoding = "utf-8") as f:
        json.dump(items_as_dicts, f, indent=2, ensure_ascii= False)
        
def load_library(filepath: Path = BASE_PATH) -> Library:
    media_library = Library()

    if not filepath.exists():
        return media_library  # first run: nothing saved yet

    with filepath.open("r", encoding="utf-8") as f:
        items_as_dicts = json.load(f)

    for data in items_as_dicts:
        item_type = data.get("type")
        cls = TYPE_MAP.get(item_type)

        if cls is None:
            # Unknown item type in file — skip it safely
            continue

        item = cls.from_dict(data)
        media_library.add_item(item)

    return media_library