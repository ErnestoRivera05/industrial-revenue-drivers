from pathlib import Path
import pandas as pd

# Raíz del proyecto (INDUSTRIA_OPTIMIZACION)
BASE_DIR = Path(__file__).resolve().parents[1]

# Carpeta de datos crudos
RAW_DIR = BASE_DIR / "data" / "raw"  # Unir las rutas


def load_produccion():
    return pd.read_csv(RAW_DIR / "produccion_historica.csv")


def load_ventas():
    return pd.read_csv(RAW_DIR / "ventas_historicas.csv")


def load_staff():
    return pd.read_csv(RAW_DIR / "personal_lineas.csv")


def load_inventario():
    return pd.read_csv(RAW_DIR / "inventario_materias_primas.csv")


def load_mantenimiento():
    return pd.read_csv(RAW_DIR / "mantenimiento_lineas.csv", encoding="utf-8-sig")
