def add_productividad(df):
    df["productividad"] = df["unidades_producidas"] / df["operarios"]
    return df


def add_eficiencia_laboral(df):
    df["eficiencia_laboral"] = df["horas_trabajadas"] / df["horas_trabajo_disponibles"]
    return df


def add_unidades_buenas(df):
    df["unidades_buenas"] = df["unidades_producidas"] - df["defectos"]
    return df


def add_tasa_defectos(df):
    df["tasa_defectos"] = df["defectos"] / df["unidades_producidas"]
    return df


def add_disponibilidad(df):
    df["disponibilidad"] = 1 - (
        df["duracion_total_horas"] / df["horas_trabajo_disponibles"]
    )
    return df


# Bloque ventas/negocio


def add_ingresos(df):
    df["ingresos"] = df["unidades_vendidas"] * df["precio_venta"]
    return df


def add_ratio_venta(df):
    df["ratio_venta"] = df["unidades_vendidas"] / df["unidades_producidas"]
    return df


# Bloque material / inventario


def add_yield_material(df):
    # Que tan bien convierte la materia prima en producto final?
    if "unidades_buenas" in df.columns:
        df["yield_material"] = df["unidades_buenas"] / df["cantidad"]
    else:
        df["yield_material"] = df["unidades_producidas"] / df["cantidad"]
    return df


# Bloque temporal


def add_time_features(df):
    df = df.sort_values("fecha")
    df["anio"] = df["fecha"].dt.year
    df["mes"] = df["fecha"].dt.month
    df["dia"] = df["fecha"].dt.day
    df["es_fin_de_mes"] = df["fecha"].dt.is_month_end.astype(int)
    return df


# Funcion para comprobar si se vende más de lo que se produce
def check_ventas_vs_produccion(df):
    errores = df[df["unidades_vendidas"] > df["unidades_producidas"]]
    if errores.empty:
        print("✔ Todo correcto: nunca se vende más de lo que se produce.")
    else:
        print("❌ ERROR: hay ventas mayores a la producción:")
    return errores


# Ver si la materia prima es suficiente


def check_materia_prima(df):
    materia = df[df["cantidad"] < df["unidades_producidas"]]
    if materia.empty:
        print("✔ Todo correcto: La materia prima es suficiente.")
    else:
        print("❌ ERROR: La materia prima no es suficiente:")
    return materia


# Funcion maestra de modulares


def add_all_features(df):
    df = add_unidades_buenas(df)
    df = add_tasa_defectos(df)
    df = add_productividad(df)
    df = add_eficiencia_laboral(df)
    df = add_disponibilidad(df)
    df = add_ingresos(df)
    df = add_ratio_venta(df)
    df = add_yield_material(df)
    df = add_time_features(df)
    return df
