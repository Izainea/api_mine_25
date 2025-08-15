from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
from api.utils import jugadores_info
import re

# Crear la instancia de FastAPI
app = FastAPI()

# Cargar los datos
df=pd.read_csv('datos/goleadores.csv')






# Modelo de Pydantic para la validación de datos
class Player(BaseModel):
    name: str
    team: str
    country: str
    team_nationality: str
    goals: int
    penalty_goals: int

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/players/")
def read_players():
    return df.to_dict(orient='records')

@app.get("/players/{player_name}")
def read_player(player_name: str):
    player_data = jugadores_info(player_name)
    if player_data:
        return player_data
    else:
        return {"error": "Player not found"}

