from dotenv import load_dotenv
load_dotenv()

import pandas as pd
from pydantic import BaseModel
from google import genai
from google.genai import types
import json

client = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))

class Pedido(BaseModel):
    cantidad: int
    proveedor: str
    producto: str
    importe_eur: float
    urgente: bool

client = genai.Client()

correos = [
    "Hola, desde Suministros Vidal os confirmamos 200 cajas de guantes por 1.450 euros. Lo necesitamos esta semana sin falta.",
    "Buenas, Farmalab os envía la oferta de 50 kits de sutura a 980€. Sin prisa, podéis responder el mes que viene.",
    "Urgente: Logística Ebre cobra 2.300,50 EUR por el transporte de los palés a Brasil. Necesitan confirmación hoy.",
]

client = genai.Client()  # el cliente normal

filas = []
for texto in correos:
    prompt = f"""Extrae los datos de este correo. Responde SOLO con un JSON con estas claves:
proveedor (texto), producto (texto), importe_eur (número con punto decimal), urgente (true/false), cantidad (número entero, o null si el correo no la indica).

Correo: {texto}"""
    resp = client.models.generate_content(model="gemini-2.5-flash", contents=prompt)
    limpio = resp.text.strip().removeprefix("```json").removesuffix("```").strip()
    filas.append(Pedido.model_validate_json(limpio).model_dump())

df = pd.DataFrame(filas)
print(df)