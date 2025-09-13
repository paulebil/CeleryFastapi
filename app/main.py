import os
from fastapi import FastAPI, UploadFile, File
from .tasks import convert_to_pdf_task

app = FastAPI()

UPLOAD_DIR = "/converted_files"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/convert/")
async def convert_document(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    # Save uploaded file
    with open(file_path, "wb") as f:
        f.write(await file.read())

    # Send task to Celery
    task = convert_to_pdf_task.delay(file_path, file.filename)
    return {"task_id": task.id, "status": "Processing"}

@app.get("/result/{task_id}")
def get_result(task_id: str):
    from .celery_app import celery_app
    result = celery_app.AsyncResult(task_id)
    if result.ready():
        return {"task_id": task_id, "status": "Completed", "result": result.result}
    return {"task_id": task_id, "status": "Processing"}
