import streamlit as st
import requests

st.title("Simulador de Chipás Artesanales 🧀")

# Obtener chipás desde el backend
chipas = requests.get("http://localhost:8000/chipas/").json()

# Crear lista de nombres para el desplegable
nombres_chipas = [chipa["nombre"] for chipa in chipas]

# Desplegable para seleccionar chipá
seleccionada = st.selectbox("Elegí una chipá para simular:", nombres_chipas)

# Buscar la chipá seleccionada
chipa = next(c for c in chipas if c["nombre"] == seleccionada)

# Agregar ingredientes según el nombre
if chipa["nombre"] == "Chipá con Salame":
    chipa["ingredientes"] = "receta original Emboscada, fécula de mandioca, queso, salame"
elif chipa["nombre"] == "Chipá con Queso":
    chipa["ingredientes"] = "receta original Emboscada, fécula de mandioca, queso cremoso"
else:
    chipa["ingredientes"] = "receta original Emboscada, fécula de mandioca, queso"

# Mostrar datos
st.subheader(chipa["nombre"])
st.write(f"Variante: {chipa['variante']}")
st.write(f"Ingredientes: {chipa['ingredientes']}")
st.write(f"Precio base: ${chipa['precio_base']}")
st.write(f"Margen aplicado: {int(chipa['margen'] * 100)}%")
precio_final = round(chipa["precio_base"] * (1 + chipa["margen"]), 2)
st.success(f"Precio final sugerido: ${precio_final}")