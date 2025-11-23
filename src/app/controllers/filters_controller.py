from fastapi import APIRouter, Depends
from typing import List
from app.model import PlayerCharacter
from app.db import get_db, get_client, MONGO_DB


router = APIRouter(prefix="/stats", tags=["Stats"])

@router.get("/fist_20", response_model=List[PlayerCharacter], status_code=200)
async def get_characters(db=Depends(get_db)):
    return await db.characters_data.find().to_list(length=20)

@router.get("/characters/experienced",summary="Experienced characters", response_model=List[PlayerCharacter])
async def get_experienced_characters(db=Depends(get_db)) -> List[PlayerCharacter]:
    query = {
        "Level": {"$gte": 15},
        "State": "Alive",
        "Played_sessions": {"$gte": 130}
    }

    characters = await db.characters_data.find(query).to_list(None)
    return characters

@router.get("/class")
async def stats_class(db=Depends(get_db)):
    query = [
        {"$unwind": "$Class"},
        {"$group": {
            "_id": {"Class": "$Class"},
            "count": {"$sum": 1}
        }},
        {"$sort": {"count": -1}},
        {"$group": {
            "_id": "$_id.Class",
            "count": {"$first": "$count"}
        }},
        {"$sort": {"_id": 1}}
    ]
    
    result = await db.characters_data.aggregate(query).to_list(None)
    return [{"Class": r["_id"], "count": r["count"]} for r in result]



@router.get("/class-race")
async def stats_class_race(db=Depends(get_db)):
    query = [
        {"$unwind": "$Class"},
        {"$group": {
            "_id": {"Class": "$Class", "Race": "$Race"},
            "count": {"$sum": 1}
        }},
        {"$sort": {"count": -1}},
        {"$group": {
            "_id": "$_id.Class",
            "Race": {"$first": "$_id.Race"},
            "count": {"$first": "$count"}
        }},
        {"$sort": {"_id": 1}}
    ]
    results = await db.characters_data.aggregate(query).to_list(None)
    return [{"Class": r["_id"], "Race": r["Race"], "count": r["count"]} for r in results]

@router.get("/type_of_pj-magic_items")
async def stats_type_of_pj_magic_items(db=Depends(get_db)):
    query = [
        {"$unwind": "$Magic_items"},
        {"$group": {
            "_id": {"Type_of_pj": "$Type_of_pj", "Magic_items": "$Magic_items"},
            "count": {"$sum": 1}
        }},
        {"$sort": {"count": -1}},
        {"$group": {
            "_id": "$_id.Type_of_pj",
            "Magic_items": {"$first": "$_id.Magic_items"},
            "count": {"$first": "$count"}
        }},
        {"$sort": {"_id": 1}}
    ]
    result = await db.characters_data.aggregate(query).to_list(None)
    return [
        {
            "Type_of_pj": r["_id"],
            "Magic_item": r["Magic_items"],
            "count": r["count"],
        }
        for r in result
    ]

@router.get("/magic_items_type_of_pj-magic_items")
async def stats_magic_items_type_of_pj(db=Depends(get_db)):
    query = [
        {"$unwind": "$Magic_items"},
        {"$group": {
            "_id": {"Magic_items": "$Magic_items", "Type_of_pj": "$Type_of_pj"},
            "count": {"$sum": 1}
        }},
        {"$sort": {"count": -1}},
        {"$group": {
            "_id": "$_id.Magic_items",
            "Type_of_pj": {"$first": "$_id.Type_of_pj"},
            "count": {"$first": "$count"}
        }},
        {"$sort": {"_id": 1}}
    ]
    result = await db.characters_data.aggregate(query).to_list(None)
    return [
        {
            "Magic_item": r["_id"],
            "Type_of_pj": r["Type_of_pj"],
            "count": r["count"],
        }
        for r in result
    ]    
    

@router.get("/reason-of-death")
async def stats_reason_of_death(db=Depends(get_db)):
    query = [
        {"$match": {"Reason_of_death": {"$ne": None}}},
        {"$group": {
            "_id": {"Level": "$Level", "Reason_of_death": "$Reason_of_death"},
            "count": {"$sum": 1}
        }},
        {"$sort": {"count": -1}},
        {"$group": {
            "_id": "$_id.Level",
            "Reason_of_death": {"$first": "$_id.Reason_of_death"},
            "count": {"$first": "$count"}
        }},
        {"$sort": {"_id": 1}}
    ]

    result = await db.characters_data.aggregate(query).to_list(None)
    return [
        {"Level": r["_id"], "Reason_of_death": r["Reason_of_death"], "count": r["count"]}
        for r in result
    ]

@router.get("/reason-of-retirement")
async def stats_reason_of_retirement(db=Depends(get_db)):
    query = [
        {"$match": {"Reason_of_retirement": {"$ne": None}}},
        {"$group": {
            "_id": {"Level": "$Level", "Reason_of_retirement": "$Reason_of_retirement"},
            "count": {"$sum": 1}
        }},
        {"$sort": {"count": -1}},
        {"$group": {
            "_id": "$_id.Level",
            "Reason_of_retirement": {"$first": "$_id.Reason_of_retirement"},
            "count": {"$first": "$count"}
        }},
        {"$sort": {"_id": 1}}
    ]

    result = await db.characters_data.aggregate(query).to_list(None)
    return [
        {"Level": r["_id"], "Reason_of_retirement": r["Reason_of_retirement"], "count": r["count"]}
        for r in result
    ]
