import json
from fastapi import APIRouter, Depends
from typing import List
from app.model import PlayerCharacter
from app.db import get_db, get_client, MONGO_DB
from pathlib import Path
import pandas as pd
from fastapi.responses import FileResponse

CHARACTERS_JSON_PATH = Path("app/files/Characters_collections.json")

router = APIRouter(prefix="/db", tags=["DB"])

@router.on_event("startup")
async def startup_db():
    get_client()

@router.get("/databases", summary="List available databases")
async def list_databases():
    client = get_client()
    dbs = await client.list_database_names()
    return {"databases": dbs}

@router.post("/characters-database/init", summary="Initialize the mongo_db database and character collection")
async def init_mongo_db(db=Depends(get_db)):

    if "characters_data" not in await db.list_collection_names():
        await db.create_collection("characters_data")
        return {"message": "Base de datos 'mongo_db' y colección 'characters_data' creadas"}
    return {"message": "Collection 'characters_data' already exist"}

@router.post("/manual-characters-creation", summary="Load Characters Manually")
async def manual_characters_creation(db=Depends(get_db)):

    if "characters_data" not in await db.list_collection_names():
        await db.create_collection("characters_data")
    
    characters = [
        {
            "Player": "Leo87",
            "Name": "Farlen",
            "Race": "Elf",
            "Level": 11,
            "Class": ["Rogue", "Warlock"],
            "Subclass": ["Swashbuckler"],
            "Type_of_pj": "Combat",
            "Feats": [],
            "Spells": ["Booming_blade"],
            "Magic_items": ["Farlens_dage", "Crows_wings", "Wand_of_detection"],
            "State": "Alive",
            "Played_sessions": 120
        },
        {
            "Player": "Jorge Diaz",
            "Name": "Glerorl",
            "Race": "Half-Elf",
            "Level": 10,
            "Class": ["Ranger"],
            "Subclass": ["Hunter"],
            "Type_of_pj": "Explorer",
            "Feats": ["Sharpshooter"],
            "Spells": ["Hunters_mark", "Goodberry", "Animal_companion"],
            "Magic_items": ["Wind_god_Longbow"],
            "State": "Alive",
            "Played_sessions": 90
        },
        {
            "Player": "Jufww",
            "Name": "Drann",
            "Race": "Half-Orc",
            "Level": 10,
            "Class": ["Fighter"],
            "Subclass": ["Champion"],
            "Type_of_pj": "Combat",
            "Feats": ["Chromatic_dragons_gift"],
            "Spells": [],
            "Magic_items": ["Borg_maul", "Drann_banjo"],
            "State": "Alive",
            "Played_sessions": 103
        },
        {
            "Player": "Glottee",
            "Name": "Arthur",
            "Race": "Human",
            "Level": 7,
            "Class": ["Wizard"],
            "Subclass": ["School_of_Abjuration"],
            "Type_of_pj": "Rol",
            "Feats": ["Skilled"],
            "Spells": [],
            "Magic_items": ["Abjuration_gifts"],
            "State": "Dead",
            "Played_sessions": 46,
            "Reason_of_death": "Dungeon_tramp"
        },
        {
            "Player": "Kiwi",
            "Name": "Quivyre",
            "Race": "Elf",
            "Level": 8,
            "Class": ["Cleric"],
            "Subclass": ["Trickery"],
            "Type_of_pj": "Explorer",
            "Feats": [],
            "Spells": [],
            "Magic_items": [],
            "State": "Retired",
            "Played_sessions": 78,
            "Reason_of_retirement": "Objetive_done"
        }
    ]

    await db.characters_data.insert_many(characters)
    return {"message": "Characters loaded correctly"}


@router.post("/characters-creation", summary="Load Characters ") 
async def characters_creation(characters: List[PlayerCharacter],db=Depends(get_db)):

    if "characters_data" not in await db.list_collection_names():
        await db.create_collection("characters_data")
    await db.characters_data.insert_many(characters)
    return {"message": "Characters loaded correctly"}


@router.post("/use_preload_json", summary="Upload Json ") 
async def use_preload_json(db=Depends(get_db)):

    if "characters_data" not in await db.list_collection_names():
        await db.create_collection("characters_data")

    with open(CHARACTERS_JSON_PATH) as file:
        data = json.load(file)
        await db.characters_data.insert_many(data)
    
    return {"message": "Characters loaded correctly"}


@router.get("/export-all-characters-csv", summary="Export all Characters CSV")
async def export_all_characters_to_csv(db=Depends(get_db)):
    
    characters = await db.characters_data.find({}).to_list(None)

    if not characters:
        return {"message": "No hay personajes cargados para exportar."}

    df = pd.DataFrame(characters)
    csv_path = "all_characters_export.csv"
    df = df.drop(columns=["_id"], errors="ignore")
    df.to_csv(csv_path, index=False)

    
    return FileResponse(
        path=csv_path,
        media_type="text/csv",
        filename="all_characters_export.csv"
    )

