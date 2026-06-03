"""
Module Main - Module principal du projet
Contient ....
utilisation .....

"""
from datetime import date
from typing import List
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="API de gestion de tâches et ouvriers",
    description="TP2 - FastAPI, Git, Docker et Docker Compose",
    version="1.0.0"
)


class Task(BaseModel):
    id: int
    nom: str
    description: str
    date_debut: date
    duree: int


class Worker(BaseModel):
    id: int
    nom: str
    qualification: str
    anciennete: int


class Assignment(BaseModel):
    task_id: int
    worker_id: int
    date_assignation: date


tasks: List[Task] = []
workers: List[Worker] = []
assignments: List[Assignment] = []


@app.get("/")
def home():
    return {"message": "Bienvenue dans l'API de gestion de tâches et ouvriers"}


@app.get("/tasks")
def get_tasks():
    return tasks


@app.post("/tasks")
def add_task(task: Task):
    for t in tasks:
        if t.id == task.id:
            raise HTTPException(status_code=400, detail="Une tâche avec cet ID existe déjà")
    tasks.append(task)
    return {"message": "Tâche ajoutée avec succès", "task": task}


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=404, detail="Tâche non trouvée")


@app.get("/tasks/search/{keyword}")
def search_task(keyword: str):
    result = [
        task for task in tasks
        if keyword.lower() in task.description.lower()
        or keyword.lower() in task.nom.lower()
    ]
    return result


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            tasks.remove(task)
            return {"message": "Tâche supprimée avec succès"}
    raise HTTPException(status_code=404, detail="Tâche non trouvée")


@app.get("/workers")
def get_workers():
    return workers


@app.post("/workers")
def add_worker(worker: Worker):
    for w in workers:
        if w.id == worker.id:
            raise HTTPException(status_code=400, detail="Un ouvrier avec cet ID existe déjà")
    workers.append(worker)
    return {"message": "Ouvrier ajouté avec succès", "worker": worker}


@app.get("/workers/{worker_id}")
def get_worker(worker_id: int):
    for worker in workers:
        if worker.id == worker_id:
            return worker
    raise HTTPException(status_code=404, detail="Ouvrier non trouvé")


@app.get("/workers/search/{keyword}")
def search_worker(keyword: str):
    result = [
        worker for worker in workers
        if keyword.lower() in worker.qualification.lower()
        or keyword.lower() in worker.nom.lower()
    ]
    return result


@app.delete("/workers/{worker_id}")
def delete_worker(worker_id: int):
    for worker in workers:
        if worker.id == worker_id:
            workers.remove(worker)
            return {"message": "Ouvrier supprimé avec succès"}
    raise HTTPException(status_code=404, detail="Ouvrier non trouvé")


@app.post("/assignments")
def assign_task(assignment: Assignment):
    task_exists = any(task.id == assignment.task_id for task in tasks)
    worker_exists = any(worker.id == assignment.worker_id for worker in workers)

    if not task_exists:
        raise HTTPException(status_code=404, detail="Tâche non trouvée")

    if not worker_exists:
        raise HTTPException(status_code=404, detail="Ouvrier non trouvé")

    assignments.append(assignment)
    return {
        "message": "Tâche assignée avec succès",
        "assignment": assignment
    }


@app.get("/assignments")
def get_assignments():
    return assignments
