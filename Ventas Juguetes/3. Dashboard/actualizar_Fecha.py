import pandas as pd
import random

ventas = pd.read_csv("3. Dashboard/Ventas sinteticas realistas.csv")

for i,row in ventas.iterrows():
    if row["id_pais"] == "JP":
        año = random.randint(2022,2024) 
        meses = list(range(1, 13))
        pesos = [0.15 if m in [4,5,6,10,12] else 0.05 for m in meses]
        mes = random.choices(meses, weights=pesos, k=1)[0]  
        if mes == 2:
            max=28
        else:
            max=30      
        dia = random.randint(1,max)
        fechaAleatoria = str(año) + "-" + str(mes) + "-" + str(dia)        
        
        fechaNueva = pd.to_datetime(fechaAleatoria)
        # print(fechaAleatoria)
        ventas.at[i,"fecha_venta"] = fechaAleatoria

ventas.to_csv("3. Dashboard/Ventas sinteticas realistas2.csv")
# print(i)

