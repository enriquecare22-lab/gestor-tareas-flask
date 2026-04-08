# Este código implementa una pequeña aplicación web usando el framework Flask en Python.
# A continuación, te explico cómo funciona cada parte:

import json
from pathlib import Path

from flask import Flask, redirect, render_template, request

# Se crea una instancia de la aplicación Flask.
app = Flask(__name__)

ARCHIVO_TAREAS = Path(__file__).resolve().parent / "tareas.json"

# Se define una lista vacía llamada 'tareas' que almacenará las tareas.
tareas = []
# 'siguiente_id' es una variable que se usará para asignar un id único a cada tarea creada.
siguiente_id = 1


def _guardar_tareas():
    with open(ARCHIVO_TAREAS, "w", encoding="utf-8") as f:
        json.dump(
            {"tareas": tareas, "siguiente_id": siguiente_id},
            f,
            ensure_ascii=False,
            indent=2,
        )


def _cargar_tareas():
    global tareas, siguiente_id
    if not ARCHIVO_TAREAS.is_file():
        return
    try:
        with open(ARCHIVO_TAREAS, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError):
        return
    if isinstance(data, list):
        tareas = data
        siguiente_id = max((t["id"] for t in tareas), default=0) + 1
    else:
        tareas = data.get("tareas", [])
        siguiente_id = data.get("siguiente_id", 1)
    max_id = max((t["id"] for t in tareas), default=0)
    if siguiente_id <= max_id:
        siguiente_id = max_id + 1


_cargar_tareas()


# Esta función agrega una nueva tarea a la lista 'tareas'.


def agregar_tarea(texto):

    # La palabra clave 'global' se utiliza para indicar que se va a utilizar y modificar la variable global 'siguiente_id' dentro de esta función, en lugar de crear una variable local con el mismo nombre.
    global siguiente_id

    tareas.append({"id": siguiente_id, "texto": texto, "hecho": False})

    siguiente_id += 1
    _guardar_tareas()


# Esta función marca una tarea como completada buscando por su id.
def completar_tarea(id):
    for tarea in tareas:
        if tarea["id"] == id:
            tarea["hecho"] = True
            _guardar_tareas()
            break


def eliminar_tarea(tarea_id):
    for i, tarea in enumerate(tareas):
        if tarea["id"] == tarea_id:
            tareas.pop(i)
            _guardar_tareas()
            break


def editar_tarea(tarea_id, texto):
    texto = (texto or "").strip()
    if not texto:
        return
    for tarea in tareas:
        if tarea["id"] == tarea_id:
            tarea["texto"] = texto
            _guardar_tareas()
            break


# Esta ruta básica responde a la URL raíz con un mensaje de texto.
@app.route("/")
def index():
    tareas_ordenadas = sorted(tareas, key=lambda t: t["hecho"])
    return render_template("index.html", tareas=tareas_ordenadas)


@app.route("/agregar", methods=["POST"])
def route_agregar():
    texto_tarea = (request.form.get("texto_tarea") or "").strip()
    if texto_tarea:
        agregar_tarea(texto_tarea)
    return redirect("/")


@app.route("/completar/<int:tarea_id>")
def route_completar(tarea_id):
    completar_tarea(tarea_id)
    return redirect("/")


@app.route("/editar/<int:tarea_id>", methods=["POST"])
def route_editar(tarea_id):
    editar_tarea(tarea_id, request.form.get("texto_tarea"))
    return redirect("/")


@app.route("/eliminar/<int:tarea_id>", methods=["POST"])
def route_eliminar(tarea_id):
    eliminar_tarea(tarea_id)
    return redirect("/")


# Si se ejecuta este archivo directamente, se inicia el servidor en modo debug.
if __name__ == "__main__":
    app.run(debug=True)
