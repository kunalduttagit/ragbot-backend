from typing import List
from fastapi import UploadFile, BackgroundTasks
from .utils import process_and_store_text
from langchain_core.documents import Document

async def ingest_text_service(files: List[UploadFile], background_tasks: BackgroundTasks):
    """
    Reads uploaded files asynchronously, then hands the 
    data off to background tasks for processing and storage.
    """
    raw_documents = []

    for file in files:
        #Await the disk/RAM read (initally reads from RAM)
        content = await file.read()
        text = content.decode('utf-8')

        #Structure it for langchain
        doc = Document(page_content=text, metadata={"source" : file.filename})
        raw_documents.append(doc)

    #Hand off heavy task to FastAPI's background thread pool
    background_tasks.add_task(process_and_store_text, raw_documents)