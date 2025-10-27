import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.ensemble import RandomForestRegressor
import joblib # Se usa para guardar el modelo

print("--- Iniciando entrenamiento del modelo ---")

# 1. Cargar el dataset
housing = fetch_california_housing()
X = pd.DataFrame(housing.data, columns=housing.feature_names)
y = housing.target

print("Datos cargados.")

# 2. Entrenar un modelo (Random Forest en este caso)
# En un proyecto real, aquí harías train/test split, scaling, y GridSearch
model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
model.fit(X, y)

print("Modelo entrenado.")

# 3. Guardar el modelo entrenado y la lista de features
# Es VITAL guardar las features para que la API las use en el mismo orden
joblib.dump(model, 'california_housing_model.joblib')
joblib.dump(list(X.columns), 'feature_names.joblib')

print("--- Modelo y columnas guardados en archivos .joblib ---")
print("Archivos creados: 'california_housing_model.joblib' y 'feature_names.joblib'")