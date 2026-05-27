from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI()

class Task(BaseModel):
    id: int
    nom: str
    description: str
    completed: bool

tasks = []

@app.get ("/") # methode GET de HTTP
async def root():
    return{"message":"Bienvenue dans la Gestion des taches"}

@app.get ("/tasks")
async def get_tasks():
    return tasks

@app.post("/tasks") #method POST de HTTP
async def add_task(task: Task):
    for t in tasks:
        if t.id == task.id:
            raise HTTPException(status_code=400, detail="Une tâche avec cet ID existe déjà")
    tasks.append(task)
    return {"message": "Tâche ajoutée avec succès", "task": task}

@app.get("/tasks/{task_id}")
async def get_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=404, detail="Tâche non trouvée")

@app.get("/tasks/search/{keyword}")
def search_task(keyword: str):
    result = [
        task for task in tasks
        if keyword.lower() in task.description.lower()
    ]
    return result

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            tasks.remove(task)
            return {"message": "Tâche supprimée avec succès"}
    raise HTTPException(status_code=404, detail="Tâche non trouvée")
