# Gestor de tareas (Flask)

Aplicación web sencilla para crear, editar, marcar como hechas y eliminar tareas. Los datos se guardan en un archivo **JSON** en disco (`tareas.json`).

## Requisitos

- Python 3.12+ (recomendado; en despliegue ver `runtime.txt`)

## Instalación y uso en local

```bash
python -m venv venv
```

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

**macOS / Linux:**

```bash
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Abre en el navegador: [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Funcionalidades

- Listar tareas (pendientes primero, luego completadas)
- Agregar tarea (formulario POST)
- Editar texto de una tarea
- Marcar como completada (enlace GET)
- Eliminar tarea (POST, con confirmación en el navegador)
- Persistencia automática en `tareas.json` (UTF-8)

## Rutas principales

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/` | Lista de tareas |
| POST | `/agregar` | Campo formulario: `texto_tarea` |
| GET | `/completar/<id>` | Marca la tarea como hecha |
| POST | `/editar/<id>` | Campo: `texto_tarea` |
| POST | `/eliminar/<id>` | Elimina la tarea |

## Estructura del proyecto

```
.
├── app.py              # Aplicación Flask y lógica de tareas
├── templates/
│   └── index.html      # Interfaz
├── tareas.json         # Datos (se crea/actualiza al usar la app)
├── requirements.txt    # Dependencias (Flask, gunicorn)
├── Procfile            # Comando web para plataformas tipo Heroku
├── runtime.txt         # Versión de Python (Heroku)
└── README.md
```

## Despliegue

El repo incluye `requirements.txt`, `Procfile` y `runtime.txt` para despliegues al estilo **Heroku** o servicios similares (**Render**, **Railway**, etc.) con **Gunicorn**.

En muchos servicios PaaS el disco del contenedor es **efímero**: `tareas.json` puede perderse al reiniciar o al redesplegar. Para datos duraderos en producción conviene una base de datos (por ejemplo PostgreSQL).

## Licencia

Uso educativo / personal según lo necesites.
