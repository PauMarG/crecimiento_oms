"""
crecimiento_oms.py
Autor: Paula Martinez Giraudo
Date: Agosto 2025
Version: 1.9

Descripction:
    Este script permite ingresar datos de altura y peso de un niño o niña de 0 a 5 años,
    compararlos con tablas de percentiles de la OMS y generar gráficos que muestran
    la posición de cada niño/a respecto a la población de referencia.

Use:
    python crecimiento_oms.py

Dependencies:
    - os
    - pandas
    - matplotlib
    - tkinter
    (instalables desde requirements.txt)

Necessary files:
    - who_height_weight_boys_0_5.csv
    - who_height_weight_boys_5_19.csv
    - who_height_weight_girls_0_5.csv
    - who_height_weight_girls_5_19.csv

"""

# Importar modulos necesarios

import tkinter as tk
from tkinter import messagebox
import pandas as pd
import matplotlib.pyplot as plt
import os

# Carga de datos de parte del usuario
datos_usuarios = []


def agregar_registro():
    try:
        nombre = entry_nombre.get()
        sexo = var_sexo.get()
        edad_anios = int(entry_edad_anios.get())
        edad_meses = int(entry_edad_meses.get())
        altura = float(entry_altura.get())
        peso = float(entry_peso.get()) / 1000  # gramos a kg
        edad_total_meses = edad_anios * 12 + edad_meses

        if not nombre or sexo not in ["M", "F"]:
            raise ValueError("Faltan datos obligatorios")

        niño_existente = next(
            (n for n in datos_usuarios if n["nombre"] == nombre and n["sexo"] == sexo),
            None,
        )
        if niño_existente:
            niño_existente["registros"].append(
                {"edad_meses": edad_total_meses, "altura": altura, "peso": peso}
            )
        else:
            datos_usuarios.append(
                {
                    "nombre": nombre,
                    "sexo": sexo,
                    "registros": [
                        {"edad_meses": edad_total_meses, "altura": altura, "peso": peso}
                    ],
                }
            )
        messagebox.showinfo("Éxito", f"Datos cargados para {nombre}")
    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un error: {e}")


# Cargar los percentiles de altura
def cargar_percentiles_altura(sexo, edad_meses_max):
    genero = "boys" if sexo == "M" else "girls"
    archivos = (
        [f"tab_lhfa_{genero}_p_0_2.csv"]
        if edad_meses_max <= 24
        else [f"tab_lhfa_{genero}_p_0_2.csv", f"tab_lhfa_{genero}_p_2_5.csv"]
    )
    dfs = []
    for archivo in archivos:
        if os.path.exists(archivo):
            df = pd.read_csv(archivo)
            df.columns = df.columns.str.strip()
            for col in df.columns:
                if col != "Month":
                    df[col] = df[col].astype(str).str.replace(",", ".").astype(float)
            dfs.append(df)
    if dfs:
        return (
            pd.concat(dfs, ignore_index=True)
            .sort_values("Month")
            .drop_duplicates("Month")
        )
    return None


# Cargar los percentiles de peso
def cargar_percentiles_peso(sexo):
    archivo = f"tab_wfa_{'boys' if sexo == 'M' else 'girls'}_p_0_5.csv"
    if os.path.exists(archivo):
        df = pd.read_csv(archivo)
        df.columns = df.columns.str.strip()
        for col in df.columns:
            if col != "Month":
                df[col] = df[col].astype(str).str.replace(",", ".").astype(float)
        return df
    return None


# Guardar los graficos realizados
def guardar_grafico(nombre_archivo):
    os.makedirs("graficos", exist_ok=True)
    ruta = os.path.join("graficos", nombre_archivo)
    plt.tight_layout()
    plt.savefig(ruta, dpi=300)
    print(f"Gráfico guardado en: {ruta}")


# Graficar los percentiles
def graficar():
    for niño in datos_usuarios:
        nombre = niño["nombre"]
        sexo = niño["sexo"]
        registros = niño["registros"]
        edad_meses_max = max(r["edad_meses"] for r in registros)
        edades = [r["edad_meses"] for r in registros]

        # Altura
        df_altura = cargar_percentiles_altura(sexo, edad_meses_max)
        if df_altura is not None:
            plt.figure(figsize=(10, 6))
            for p in ["P3", "P15", "P50", "P85", "P97"]:
                if p in df_altura.columns:
                    plt.plot(
                        df_altura["Month"],
                        df_altura[p],
                        linestyle="--",
                        color="gray",
                        label=f"Percentil {p[1:]}",
                    )
            alturas = [r["altura"] for r in registros]
            plt.plot(
                edades, alturas, color="red", marker="o", linewidth=2, label=nombre
            )
            plt.title(f"Altura de {nombre} (cm)")
            plt.xlabel("Edad (meses)")
            plt.ylabel("Altura (cm)")
            plt.legend()
            plt.grid(True)
            guardar_grafico(f"{nombre}_altura.png")
            plt.show()

        # Peso
        df_peso = cargar_percentiles_peso(sexo)
        if df_peso is not None:
            plt.figure(figsize=(10, 6))
            for p in ["P3", "P15", "P50", "P85", "P97"]:
                if p in df_peso.columns:
                    plt.plot(
                        df_peso["Month"],
                        df_peso[p],
                        linestyle="--",
                        color="gray",
                        label=f"Percentil {p[1:]}",
                    )
            pesos = [r["peso"] for r in registros]
            plt.plot(edades, pesos, color="red", marker="o", linewidth=2, label=nombre)
            plt.title(f"Peso de {nombre} (kg)")
            plt.xlabel("Edad (meses)")
            plt.ylabel("Peso (kg)")
            plt.legend()
            plt.grid(True)
            guardar_grafico(f"{nombre}_peso.png")
            plt.show()


# Interfaz gráfica
root = tk.Tk()
root.title("Crecimiento Infantil - OMS")
root.geometry("600x400")

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Nombre:").grid(row=0, column=0)
entry_nombre = tk.Entry(frame)
entry_nombre.grid(row=0, column=1)

tk.Label(frame, text="Sexo (M/F):").grid(row=1, column=0)
var_sexo = tk.StringVar(value="M")
tk.OptionMenu(frame, var_sexo, "M", "F").grid(row=1, column=1)

tk.Label(frame, text="Edad (años):").grid(row=2, column=0)
entry_edad_anios = tk.Entry(frame, width=5)
entry_edad_anios.grid(row=2, column=1)

tk.Label(frame, text="Edad (meses):").grid(row=3, column=0)
entry_edad_meses = tk.Entry(frame, width=5)
entry_edad_meses.grid(row=3, column=1)

tk.Label(frame, text="Altura (cm):").grid(row=4, column=0)
entry_altura = tk.Entry(frame)
entry_altura.grid(row=4, column=1)

tk.Label(frame, text="Peso (gramos):").grid(row=5, column=0)
entry_peso = tk.Entry(frame)
entry_peso.grid(row=5, column=1)

tk.Button(root, text="Agregar registro", command=agregar_registro).pack(pady=10)
tk.Button(root, text="Graficar", command=graficar).pack(pady=10)

root.mainloop()
