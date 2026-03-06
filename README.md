# API Extractora de Información
Este proyecto implementa una API simple utilizando FastAPI que permite extraer información estructurada a partir de un texto.

La API recibe un texto y devuelve:

Un resumen:

* Entidades detectadas (personas, organizaciones, fechas, lugares)

* Acciones encontradas en el texto

* Nivel de confianza

* Si se requiere aclaración

## Requisitos
Antes de ejecutar el proyecto es necesario tener instalado:

- Python 3.10 o superior

- pip

## Instalación
1. Clonar el repositorio o descargar el proyecto:
```bash
git clone https://github.com/nani-28/api_extract.git
```

2. Instalar dependencias:
```bash
pip install fastapi uvicorn
```
## Ejecutar el proyecto
Para iniciar el servidor API ejecutar en la terminal:
```bash
uvicorn main:app --reload
```

Luego abrir el navegador en:
http://127.0.0.1:8000/docs

Ahí se podrá probar la API utilizando la interfaz interactiva de Swagger.

## Endpoint disponible
### POST /extract
Este endpoint recibe un texto y devuelve información estructurada.

### Request (ejemplo)

```bash
{
  "text": "La Universidad organizará una reunión el 10 de abril de 2026 en el auditorio principal. María López coordinará el evento y se solicitará confirmar asistencia antes del 5 de abril.",
  "domain": "universidad"
}
```
### Response (ejemplo)

 ```bash
{ "summary": "La Universidad organizará una reunión el 10 de abril de 2026 en el auditorio principal. María López coordinará el evento y se solicitará confirmar asistencia antes del 5 de abril.", 
"entities": [ 
    { "name": "María López", "type": "PERSON" },
    { "name": "Universidad", "type": "ORG" },
    { "name": "10 de abril de 2026", "type": "DATE" },
    { "name": "5 de abril", "type": "DATE" }, 
    { "name": "auditorio", "type": "LOCATION" } 
    ],
     "actions": [ 
        "Confirmar asistencia", 
        "Coordinar el evento"
    ], "confidence": 0.86, 
    "needs_clarification": false,
    "clarifying_questions": []
}
 ```
