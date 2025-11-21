from fastapi import APIRouter, Depends
from app.db import get_db, get_client, MONGO_DB


router = APIRouter(prefix="/update", tags=["Update"])

@router.put("/Wizard-level-10")
async def update_Wizard_to_level_10(db=Depends(get_db)):
    result = await db.characters_data.update_many(
        {"Class": ["Wizard"]},
        {"$set": {"Level": 10}}
    )
    return {"modified_count": result.modified_count}

@router.put("/explorer-item")
async def update_explorador_item(db=Depends(get_db)):
    result = await db.characters_data.update_many(
        {"Type_of_pj": "Explorer"},
        {"$push": {"Magic_items": "Enchanted compass"}}
    )
    return {"modified_count": result.modified_count}

@router.put("/abandon-state")
async def update_Abandon_State(db=Depends(get_db)):
    result = await db.characters_data.update_many(
        {"State": "Abandon"},
        {"$set": {"State": "Inactive"}}
    )
    return {"modified_count": result.modified_count}

@router.put("/human-feats") 
async def update_human_feats(db=Depends(get_db)):
    result = await db.characters_data.update_many(
        {"Race": "Human"},
        {"$push": {"Feats": "Skill_Expert"}}
    )
    return {"modified_count": result.modified_count}

@router.put("/Levelup-low-levels")
async def update_levelUp_low_level(db=Depends(get_db)):
    result = await db.characters_data.update_many(
        {"Level": {"$gte": 1, "$lte": 5}},
        {"$inc": {"Level": 1}}
    )
    return {"modified_count": result.modified_count}

@router.put("/default-subclass-warrior")
async def update_subclass_warrior(db=Depends(get_db)):
    result = await db.characters_data.update_many(
        {"Class": "Warrior", "Level": 3,"Subclass": None},
        {"$set": {"Subclass": "Champion"}}
    )
    return {"modified_count": result.modified_count}

@router.put("/revisar-dotes")
async def update_elf_spells(db=Depends(get_db)):
    result = await db.characters_data.update_many(
        {"Race": "Elf"},
        {"$push": {"Spells": "Frostbite"}}
    )
    return {"modified_count": result.modified_count}
