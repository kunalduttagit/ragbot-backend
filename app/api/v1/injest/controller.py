from fastapi import APIRouter, UploadFile, File, BackgroundTasks
from .service import ingest_text_service
from typing import List

router = APIRouter()

@router.post('/text')
async def injest_text(
    background_tasks: BackgroundTasks,
    files : List[UploadFile] = File(...)
):
    return await ingest_text_service(files, background_tasks)
