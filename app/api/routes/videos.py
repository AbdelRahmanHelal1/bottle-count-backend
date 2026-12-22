from fastapi import APIRouter , UploadFile,Depends
from app.core import config
from app.database.connection import get_db
from app.database.models import CountResult

router=APIRouter(prefix="/videos",tags=["videos"])


@router.post("/Upload")
async def Upload_Video(file:UploadFile):
    config.STORAGE_DIR.mkdir(parents=True,exist_ok=True)
    destination =config.STORAGE_DIR/file.filename
    content= await file.read()
    destination.write_bytes(content)
    return {"filename": file.filename, "size": len(content)}

@router.get("/result")
async def result_Video(db=Depends(get_db)):


    result=db.query(CountResult).all()
    
    return {
        "result":result
    }
