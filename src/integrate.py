def merge_production_sales(prod, ventas):
    return prod.merge(ventas, how="left", on=["fecha", "linea", "producto"])


def merge_with_staff(df, staff):
    return df.merge(staff, how="left", on=["fecha", "linea"])


def merge_with_maintenance(df, mantenimiento):
    return df.merge(mantenimiento, how="left", on=["fecha", "linea"])


def merge_with_inventory(df, inventario):
    return df.merge(inventario, how="left", on=["fecha"])


def integrate_all(prod, ventas, staff, mantenimiento, inventario):
    df = merge_production_sales(prod, ventas)
    df = merge_with_staff(df, staff)
    df = merge_with_maintenance(df, mantenimiento)
    df = merge_with_inventory(df, inventario)
    return df
