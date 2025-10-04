import pandas as pd

# Cargar datasets
df_prod = pd.read_csv("Juguetes_Educativos.csv")
df_rango = pd.read_csv("Edad_Juguete.csv")

# Unir productos con su rango de edad
df = df_prod.merge(df_rango, left_on="RangoEdadID", right_on="id", how="left")

# Paso 1: Peso base según rango de edad
peso_rangos = {
    1: 2.0,  # 0 a 1 año
    2: 3.0,  # 1 a 2 años
    3: 5.0,  # 2 a 4 años
    4: 5.0,  # 4 a 6 años
    5: 3.5,  # 7 a 10 años
    6: 2.5,  # 9 a 12 años
    7: 1.5   # 12 a 15 años
}
df["peso"] = df["RangoEdadID"].map(peso_rangos)

# Paso 2: Ajuste por precio
def ajuste_precio(p):
    if p < 10:
        return 0.8  # muy barato, menos atractivo
    elif p <= 25:
        return 1.2  # rango óptimo de compra
    else:
        return 0.6  # caro, menos común
df["peso"] *= df["Precio"].apply(ajuste_precio)

# Paso 3: Ajuste por marca/tipo popular
def ajuste_marca(nombre):
    nombre = nombre.lower()
    if "lego" in nombre or "osmo" in nombre or "arduino" in nombre:
        return 1.5
    elif "montessori" in nombre or "stem" in nombre or "coding" in nombre:
        return 1.3
    else:
        return 1.0
df["peso"] *= df["Producto"].apply(ajuste_marca)

# Paso 4: Normalizar pesos
df["peso"] /= df["peso"].sum()

# Guardar resultados
df.to_csv("productos_con_peso.csv", index=False)
print("Pesos ajustados con base en rango de edad actualizado + precio + marca.")
