import pandas as pd


def check_nulls(df):
    """Retorna la cantidad de nulos por columna."""
    return df.isnull().sum()


def check_duplicates(df):
    """Cantidad de filas duplicadas."""
    return df.duplicated().sum()


def drop_duplicates(df):
    """Elimina duplicados."""
    return df.drop_duplicates()


def fix_types(df, conversions):
    """
    Convierte tipos de datos según diccionario:
    conversions = {"columna": tipo}
    """
    for col, dtype in conversions.items():
        df[col] = df[col].astype(dtype)
    return df


def parse_dates(df, col):
    """Convierte una única columna en fecha."""
    df[col] = pd.to_datetime(df[col], errors="coerce")
    return df
