from fastapi import APIRouter, Depends
from typing import List
from app.model import PlayerCharacter
from app.db import get_db, get_client, MONGO_DB


router = APIRouter(prefix="/delete", tags=["Delete"])

@router.delete("/all")
async def delete_all_characters(db=Depends(get_db)):
    result = await db["characters_data"].delete_many({})
    return {
        "deleted_count": result.deleted_count,
        "message": "Todos los documentos fueron eliminados."
    }

@router.delete("/level-1")
async def delete_level_1(db=Depends(get_db)):
    result = await db.characters_data.delete_many({"Level": 1})
    return {"deleted_count": result.deleted_count}

@router.delete("/no-name")
async def delete_no_name(db=Depends(get_db)):
    result = await db.characters_data.delete_many({"Name": None})
    return {"deleted_count": result.deleted_count}

@router.delete("/inactive")
async def delete_inactivos(db=Depends(get_db)):
    result = await db.characters_data.delete_many({"State": "Inactive"})
    return {"deleted_count": result.deleted_count}

@router.delete("/without-magic-items")
async def delete_without_magic_items(db=Depends(get_db)):
    result = await db.characters_data.delete_many({"Magic_items": {"$size": 0}})
    return {"deleted_count": result.deleted_count}

@router.delete("/without-feats")
async def delete_without_feats(db=Depends(get_db)):
    result = await db.characters_data.delete_many({"Feats": {"$size": 0}})
    return {"deleted_count": result.deleted_count}

@router.delete("/low-level-half-orc")
async def delete_low_level_halforc(db=Depends(get_db)):
    result = await db.characters_data.delete_many(
        {"Race": "Half-Orc", "Level": {"$lt": 5}}
    )
    return {"deleted_count": result.deleted_count}

@router.delete("/kick-player/{player}")
async def delete_player(db=Depends(get_db), player: str = None):
    result = await db.characters_data.delete_many(
        {"Player": player}
    )
    return {"deleted_count": result.deleted_count}
