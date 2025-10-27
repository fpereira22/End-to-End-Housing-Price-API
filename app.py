import streamlit as st
import requests
import json
import pandas as pd

# --- Configuración de la Página ---
st.set_page_config(
    page_title="Predicción de Viviendas",
    page_icon="🏠",
    layout="wide"
)

# --- Título de la App ---
st.title('Predicción de Precios de Viviendas en California')
st.markdown("Esta app consume una API de FastAPI para predecir el valor de una vivienda.")

# --- URL de la API (Asegúrate de que esté corriendo) ---
API_URL = "http://127.0.0.1:8000/predict"

# --- Barra Lateral (Sidebar) para Inputs ---
st.sidebar.header('Ingresar Características de la Vivienda:')

# Valores por defecto para los sliders (basados en la media del dataset)
default_values = {
    'MedInc': 3.87,
    'HouseAge': 28.64,
    'AveRooms': 5.43,
    'AveBedrms': 1.10,
    'Population': 1425.48,
    'AveOccup': 3.07,
    'Latitude': 35.63,
    'Longitude': -119.57
}

# Creamos los sliders en la barra lateral
med_inc = st.sidebar.slider('Ingreso Medio (MedInc)', 0.5, 15.0, default_values['MedInc'], step=0.1)
house_age = st.sidebar.slider('Edad Media (HouseAge)', 1.0, 52.0, default_values['HouseAge'], step=1.0)
ave_rooms = st.sidebar.slider('Promedio Habitaciones (AveRooms)', 1.0, 142.0, default_values['AveRooms'], step=0.5)
ave_bedrms = st.sidebar.slider('Promedio Dormitorios (AveBedrms)', 0.5, 34.0, default_values['AveBedrms'], step=0.1)
population = st.sidebar.slider('Población (Population)', 3.0, 37300.0, default_values['Population'], step=100.0)
ave_occup = st.sidebar.slider('Promedio Ocupantes (AveOccup)', 0.7, 1243.0, default_values['AveOccup'], step=0.1)
latitude = st.sidebar.slider('Latitud', 32.5, 42.0, default_values['Latitude'], step=0.01)
longitude = st.sidebar.slider('Longitud', -124.3, -114.3, default_values['Longitude'], step=0.01)

# --- Botón de Predicción ---
if st.sidebar.button('Predecir Precio'):
    
    # 1. Crear el payload (JSON) para la API
    payload = {
        "MedInc": med_inc,
        "HouseAge": house_age,
        "AveRooms": ave_rooms,
        "AveBedrms": ave_bedrms,
        "Population": population,
        "AveOccup": ave_occup,
        "Latitude": latitude,
        "Longitude": longitude
    }
    
    # Mostrar los datos enviados a la API
    st.subheader('Datos enviados a la API:')
    st.json(payload)
    
    # 2. Enviar la solicitud POST a la API de FastAPI
    try:
        response = requests.post(API_URL, json=payload, timeout=5)
        response.raise_for_status() # Lanza un error si la API devuelve un código != 200
        
        # 3. Procesar la respuesta
        result = response.json()
        
        # Extraer el precio y formatearlo
        predicted_price = result.get("predicted_price ($)", 0)
        formatted_price = f"${predicted_price:,.2f} USD"
        
        # Mostrar el resultado
        st.subheader('Respuesta de la API:')
        st.json(result)
        st.success(f'El precio predecido para la vivienda es: **{formatted_price}**')
        
    except requests.exceptions.ConnectionError:
        st.error(f"Error: No se pudo conectar a la API en {API_URL}. ¿Está corriendo el servidor de FastAPI?")
    except requests.exceptions.RequestException as e:
        st.error(f"Error al llamar a la API: {e}")
        st.error(f"Respuesta de la API (si hubo): {response.text}")