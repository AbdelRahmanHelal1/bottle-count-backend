from fastapi import APIRouter , UploadFile
from app.core import config

router=APIRouter(prefix="/videos",tags=["videos"])


@router.post("/Upload")
async def Upload_Video(file:UploadFile):
    config.STORAGE_DIR.mkdir(parents=True,exist_ok=True)
    destination =config.STORAGE_DIR/file.filename
    content= await file.read()
    destination.write_bytes(content)
    return {"filename": file.filename, "size": len(content)}


