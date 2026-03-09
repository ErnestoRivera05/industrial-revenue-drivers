import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error
import joblib


def preparar_dataset(df, target, features):
    df = df.sort_values("fecha").copy()
    df["ingresos_lag1"] = df[target].shift(1)
    df["ingresos_lag2"] = df[target].shift(2)

    features = features + ["ingresos_lag1", "ingresos_lag2"]

    X = df[features]
    y = df[target]

    mask = X.notnull().all(axis=1)
    return X[mask], y[mask]


def entrenar_modelo(  # Fase 1: Entrenar al modelo
    X, y
):  # Se puede decir que aquí nace la ecuación para crear el modelo
    modelo = LinearRegression()  # Función para entrenar el modelo
    modelo.fit(X, y)  # Aquí no está prediciendo nada sino aprendienndo la relación
    return modelo


def evaluar_modelo(modelo, X, y):  # Mide que tan bien predice mi modelo
    y_pred = modelo.predict(X)  # resultado que el modelo cree que son las ventas
    # Fase 2: Evaluar si el modelo aprendió bien o no
    mae = mean_absolute_error(
        y, y_pred
    )  # En promedio, cuantas unidades de diferencia hay entre la "y" real y lo que predijo
    mse = mean_squared_error(y, y_pred)
    rmse = np.sqrt(mse)  # Mide el error promedio pero penaliza los errores grandes
    # Aquí más que todo es para ver si realmente funciona o no, probarlo
    return mae, rmse


def guardar_modelo(modelo, ruta="output/modelo_ventas.pkl"):
    joblib.dump(modelo, ruta)


def cargar_modelo(ruta="output/modelo_ventas.pkl"):
    return joblib.load(ruta)
