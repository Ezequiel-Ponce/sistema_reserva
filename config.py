import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
#segundo elemento

DATA_DIR = os.path.join(BASE_DIR, "data")

#el de la base de datos

DATABASE = os.path.join(DATA_DIR,"reservas.db")
TITULO_SISTEMA = "SISTEMA DE RESERVA DE ESPACIOS"
ANCHO_PANTALLA = 80