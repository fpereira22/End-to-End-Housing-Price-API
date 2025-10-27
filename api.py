import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import List

# 1. Inicializar la App de FastAPI
app = FastAPI(
    title="API de Predicción de Precios de Vivienda",
    description="Una API para predecir el valor de viviendas en California usando un modelo Random Forest.",
    version="1.0"
)

# 2. Cargar el modelo y las columnas al iniciar la API
# Esto se hace una sola vez, no en cada predicción
try:
    model = joblib.load('california_housing_model.joblib')
    feature_names = joblib.load('feature_names.joblib')
    print("--- Modelo y columnas cargados exitosamente ---")
except FileNotFoundError:
    print("ERROR: Archivos del modelo no encontrados. Ejecuta 'train_model.py' primero.")
    model = None
    feature_names = None

# 3. Definir la estructura de los datos de entrada usando Pydantic
# Esto asegura que la API reciba todos los datos necesarios en el formato correcto
# Los valores 'example' se usarán en la documentación automática
class HouseFeatures(BaseModel):
    MedInc: float = Field(..., example=3.8716)
    HouseAge: float = Field(..., example=28.639486)
    AveRooms: float = Field(..., example=5.429000)
    AveBedrms: float = Field(..., example=1.096675)
    Population: float = Field(..., example=1425.476744)
    AveOccup: float = Field(..., example=3.070655)
    Latitude: float = Field(..., example=35.631861)
    Longitude: float = Field(..., example=-119.569704)
    
    # Esta clase interna es para la documentación de ejemplo en /docs
    class Config:
        schema_extra = {
            "example": {
                "MedInc": 8.3252,
                "HouseAge": 41.0,
                "AveRooms": 6.984127,
                "AveBedrms": 1.02381,
                "Population": 322.0,
                "AveOccup": 2.555556,
                "Latitude": 37.88,
                "Longitude": -122.23
            }
        }

# 4. Definir el endpoint de "home" (/)
@app.get("/")
def read_root():
    return {"message": "API de predicción de precios de vivienda de California. Visita /docs para la documentación."}

# 5. Definir el endpoint de predicción (/predict)
@app.post("/predict")
def predict_price(features: HouseFeatures):
    """
    Predice el precio de una vivienda basado en sus características.

    - **MedInc**: Ingreso medio en el bloque.
    - **HouseAge**: Edad media de la vivienda.
    - **AveRooms**: Promedio de habitaciones.
    - **AveBedrms**: Promedio de dormitorios.
    - **Population**: Población del bloque.
    - **AveOccup**: Promedio de ocupantes.
    - **Latitude**: Latitud.
    - **Longitude**: Longitud.
    
    Retorna la predicción del precio (en cientos de miles de USD).
    """
    if not model or not feature_names:
        return {"error": "Modelo no cargado. Ejecuta train_model.py primero."}
        
    try:
        # Convertir los datos de entrada Pydantic a un DataFrame de Pandas
        # Usamos feature_names para asegurar el orden correcto de las columnas
        data_dict = features.model_dump()
        data_df = pd.DataFrame([data_dict])[feature_names] 
        
        # Realizar la predicción
        prediction = model.predict(data_df)
        
        # El resultado es un array (ej. [4.526]), extraemos el primer valor
        predicted_price = float(prediction[0])
        
        # El target original está en unidades de $100,000
        # Lo convertimos a un valor en dólares
        actual_price = predicted_price * 100000 
        
        return {
            "prediction_raw (en 100k)": predicted_price,
            "predicted_price ($)": actual_price
        }
    except Exception as e:
        return {"error": f"Error durante la predicción: {str(e)}"}