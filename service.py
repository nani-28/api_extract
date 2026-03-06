import re
from models import ExtractResponse, Entity

def extract_information(text: str, domain: str):

    entities = []

    # Detectar PERSONAS
    person_pattern = r"[A-ZÁÉÍÓÚ][a-záéíóú]+ [A-ZÁÉÍÓÚ][a-záéíóú]+"
    persons = re.findall(person_pattern, text)

    for p in persons:
        if "Universidad" in p:
            continue
        entities.append(Entity(name=p, type="PERSON"))

    # Detectar ORGANIZACIONES
    if "universidad" in text.lower():
        entities.append(Entity(name="Universidad", type="ORG"))  

    # Detectar FECHAS
    date_pattern = r"\d{1,2}\s+de\s+[a-zA-Z]+(?:\s+de\s+\d{4})?"
    date_pattern2 = r"la próxima\s+[a-zA-Z]+"
    date_pattern3 = r"el próximo\s+[a-zA-Z]+"
    dates = re.findall(date_pattern, text)
    dates += re.findall(date_pattern2, text)
    dates += re.findall(date_pattern3, text)

    for d in dates:
        entities.append(Entity(name=d, type="DATE"))
    
    # Detectar LUGARES
    location_keywords = ["auditorio", "sala", "edificio", "aula"]

    for word in location_keywords:
        if word in text.lower():
            entities.append(Entity(name=word, type="LOCATION"))

    # RESUMEN (máx 60 palabras)
    words = text.split()
    summary = " ".join(words[:60])

    # ACCIONES
    actions = []

    if "confirmar" in text.lower():
        actions.append("Confirmar asistencia antes de"+" el "+dates[1] if dates else " la fecha límite")
    
    if "coordinar" in text.lower():
        actions.append("Coordinar logística del evento con "+persons [1] if persons else " el responsable") 


    # VERIFICAR SI FALTA INFORMACIÓN
    entity_types = [e.type for e in entities]

    needs_clarification = False
    questions = []

    if "DATE" not in entity_types:
        needs_clarification = True
        questions.append("¿Cuál es la fecha exacta de la reunión?")

    if "LOCATION" not in entity_types:
        needs_clarification = True
        questions.append("¿Dónde se realizará la reunión?")

    if "PERSON" not in entity_types:
        needs_clarification = True
        questions.append("¿Quién será la persona responsable?")

    # CONFIDENCE
    confidence = 0.86 if not needs_clarification else 0.42

    return ExtractResponse(
        summary=summary,
        entities=entities,
        actions=actions,
        confidence=confidence,
        needs_clarification=needs_clarification,
        clarifying_questions=questions if needs_clarification else []
    )