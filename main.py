from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import algoritmos as algo  # Aquí conecta con tu archivo algoritmos.py

app = FastAPI(title="API de Criptografía")

# --- 1. PLANTILLAS DE DATOS (Lo que la API recibe) ---
class DatosCesar(BaseModel):
    texto: str
    llave: int

class DatosAfin(BaseModel):
    texto: str
    llave: List[int]  # Ej. [3, 5] para encriptar | [3, 5, 9] para desencriptar

class DatosVigenere(BaseModel):
    texto: str
    llave: str

class DatosRSA(BaseModel):
    p: int
    q: int
    e: int
    texto: str

class DatosRSADescifrar(BaseModel):
    p: int
    q: int
    e: int
    cifrado: List[int]

# --- 2. RUTAS DE LA API (Lo que la API responde) ---
@app.get("/")
def inicio():
    return {"mensaje": "API de Criptografía activa. Ve a /docs para probar."}

@app.get("/afin/generar-llaves")
def api_llaves_afin():
    return {"llaves": algo.generador_llaves()}

@app.post("/cesar/encriptar")
def api_cesar_enc(datos: DatosCesar):
    return {"resultado": algo.cesar(datos.texto, datos.llave)}

@app.post("/cesar/desencriptar")
def api_cesar_dec(datos: DatosCesar):
    return {"resultado": algo.desencriptar(datos.texto, datos.llave)}

@app.post("/afin/encriptar")
def api_afin_enc(datos: DatosAfin):
    return {"resultado": algo.afin(datos.texto, datos.llave)}

@app.post("/afin/desencriptar")
def api_afin_dec(datos: DatosAfin):
    return {"resultado": algo.desencriptado_afin(datos.texto, datos.llave)}

@app.post("/vigenere/encriptar")
def api_vigenere_enc(datos: DatosVigenere):
    return {"resultado": algo.viginiere(datos.texto, datos.llave)}

@app.post("/vigenere/desencriptar")
def api_vigenere_dec(datos: DatosVigenere):
    return {"resultado": algo.desencriptado_viginiere(datos.texto, datos.llave)}

@app.post("/rsa/encriptar")
def api_rsa_enc(datos: DatosRSA):
    return {"cifrado": algo.RSA(datos.p, datos.q, datos.e, datos.texto)}

@app.post("/rsa/desencriptar")
def api_rsa_dec(datos: DatosRSADescifrar):
    return {"mensaje": algo.descifrar_RSA(datos.e, datos.p, datos.q, datos.cifrado)}