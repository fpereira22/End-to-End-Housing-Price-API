# 🚀 MLOps End-to-End: API de Predicción de Precios de Vivienda en California

Este proyecto demuestra un ciclo completo de Machine Learning, desde el entrenamiento de un modelo hasta su despliegue como una API funcional y la creación de una aplicación web interactiva para consumir las predicciones en tiempo real.

El objetivo es predecir el precio mediano de una vivienda en un distrito de California, basado en 8 características de dicho distrito, utilizando el dataset "California Housing" de Scikit-learn.

---

## 🛠️ Stack Tecnológico

* **Entrenamiento del Modelo:** Python, Scikit-learn (`RandomForestRegressor`), Pandas
* **API (Backend):** FastAPI
* **Servidor API:** Uvicorn
* **App Web (Frontend):** Streamlit
* **Serialización (Guardado de Modelo):** Joblib

---

## 📂 Estructura del Proyecto

El proyecto se divide en tres componentes principales que deben estar en la misma carpeta para un correcto funcionamiento.

```
.
├── 📄 train_model.py
├── 📄 api.py
├── 📄 app.py
├── 📄 requirements.txt
│
├── 🔒 california_housing_model.joblib  (Generado por train_model.py)
└── 🔒 feature_names.joblib           (Generado por train_model.py)
```

1. **`train_model.py`** : Carga el dataset, entrena un modelo `RandomForestRegressor` y guarda el modelo serializado (`.joblib`) junto con la lista de nombres de las características (features).
2. **`api.py`** : Carga el modelo guardado y expone un *endpoint* (`/predict`) usando FastAPI. Este endpoint recibe las 8 características en formato JSON, las procesa como un DataFrame de Pandas (asegurando el orden correcto de las columnas) y devuelve la predicción del modelo.
3. **`app.py`** : Crea una aplicación web interactiva con Streamlit. Contiene *sliders* para que el usuario ingrese las características de la vivienda. Al presionar "Predecir", esta app envía una solicitud `POST` a la API de FastAPI y muestra el precio predecido.

---

## 🚀 Cómo Ejecutar el Proyecto

Para poner en marcha el proyecto completo, necesitarás **abrir 3 terminales separadas** en la carpeta raíz del proyecto.

### 1. Prerrequisitos

Primero, instala todas las dependencias necesarias. Crea un archivo `requirements.txt` en la carpeta del proyecto con el siguiente contenido:

 **`requirements.txt`** :

```
scikit-learn
pandas
fastapi
uvicorn[standard]
streamlit
requests
```

Luego, instala las librerías ejecutando el siguiente comando en tu terminal:

**Bash**

```
pip install -r requirements.txt
```

### 2. Entrenar el Modelo (Terminal 1)

Ejecuta este script **una sola vez** para generar los archivos del modelo.

**Bash**

```
python train_model.py
```

▶️ **Resultado:** Verás mensajes en la consola indicando que el modelo fue entrenado y guardado. Dos nuevos archivos aparecerán en tu carpeta: `california_housing_model.joblib` y `feature_names.joblib`.

### 3. Iniciar la API (Terminal 2)

Inicia el servidor backend con FastAPI. **Deja esta terminal corriendo.**

**Bash**

```
uvicorn api:app --reload
```

▶️ **Resultado:** Uvicorn se iniciará, sirviendo tu API en `http://127.0.0.1:8000`.

* **Verificación (Opcional):** Puedes abrir `http://127.0.0.1:8000/docs` en tu navegador para ver la documentación interactiva de la API generada automáticamente por FastAPI y probar el endpoint.

### 4. Iniciar la Aplicación Web (Terminal 3)

Inicia la aplicación frontend de Streamlit. **Deja esta terminal corriendo.**

**Bash**

```
streamlit run app.py
```

▶️ **Resultado:** Tu navegador se abrirá automáticamente en `http://localhost:8501`.

---

## 🎯 ¡Prueba la App!

Ahora puedes interactuar con la aplicación web en tu navegador (`http://localhost:8501`).

1. Usa los **sliders** en la barra lateral izquierda para ingresar los datos de una vivienda.
2. Haz clic en el botón  **"Predecir Precio"** .
3. La app enviará los datos a tu API de FastAPI, que usará el modelo para calcular una predicción.
4. El **precio predecido** aparecerá en la pantalla principal. ¡Listo!
