from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime

app = FastAPI(title="Tareas...")

class Tarea(BaseModel):
    content: str

tareas: list[dict] = []

@app.get("/tareas/{tarea_id}")
def buscar(tarea_id: int):
    for t in tareas:
        if tarea_id == t['id']:
            return {'message': "encontrada", 'tarea': t}
    raise HTTPException(status_code=404,detail='No se encontro')

@app.get("/tareas")
def devolver():
    return {"data": tareas}

@app.post("/tareas")
def agregar(tarea: Tarea):
    id_act = tareas[-1]["id"] + 1 if tareas else 1
    nueva = {
        "id": id_act,
        "content": tarea.content,
        "time": datetime.now().strftime("%H:%M"),
        "update": False,
        "done": False}
    tareas.append(nueva)
    return {"message": "Tarea Agregada", "tarea": nueva}

@app.put("/tareas/{tarea_id}")
def actualizar(tarea_id: int,tarea : Tarea):
    for t in tareas:
        if tarea_id == t["id"]:
            t["content"], t["update"] = tarea.content, True
            return {"message": "Actualizado..","tarea": t}
    raise HTTPException(status_code=404,detail="No encontrado")

@app.delete("/tareas/{tarea_id}", status_code=204)
def borrar(tarea_id: int):
    for i,t in enumerate(tareas):
        if tarea_id == t["id"]:
            tareas.pop(i)
            return
    raise HTTPException(status_code=404,detail="No se encontro")

@app.delete("/tareas")
def borrar_todo():
    tareas.clear()
    return{'message': "Se borraron todas las tareas"}

@app.patch("/tareas/{tarea_id}")
def marcar_hecha(tarea_id: int):
    for t in tareas:
        if tarea_id == t['id']:
            t["done"] = True
            return {'message': 'Se Marco como hecha','tarea':t}
    raise HTTPException(status_code=404,detail="no se encontro")
