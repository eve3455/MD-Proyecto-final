import streamlit as st
import pandas as pd
import requests
import sqlite3
import plotly.express as px
import numpy as np

# Configuración
st.set_page_config(
    page_title="Proyecto Minería de Datos",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Proyecto de Minería de Datos")
st.markdown("---")

col1, col2, col3 = st.columns(3)

col1.info("👩‍🎓 Estudiante\n\n**Evelyn Tuba**")

col2.info("📚 Materia\n\n**Minería de Datos**")

col3.info("🌐 API\n\n**DummyJSON Products**")

st.markdown("---")
st.subheader("Evelyn Tuba")
st.write("API utilizada: https://dummyjson.com/products")

# --------------------------
# Cargar API
# --------------------------
url = "https://dummyjson.com/products"

respuesta = requests.get(url)
datos = respuesta.json()

df = pd.json_normalize(datos["products"])

# Guardar en SQLite
conexion = sqlite3.connect("productos.db")
print(df.columns)

st.success("Datos cargados correctamente desde la API y almacenados en SQLite.")
st.header("🔍 Exploración de Datos")

opcion = st.selectbox(
    "Seleccione una opción",
    (
        "Primeros registros",
        "Información general",
        "Tipos de datos",
        "Estadísticas",
        "Valores únicos",
        "Valores nulos",
        "Dimensiones"
    )
)

# --------------------------
# Primeros registros
# --------------------------

if opcion == "Primeros registros":

    st.subheader("Primeros 10 registros")

    st.dataframe(df.head(10))

# --------------------------
# Información general
# --------------------------

elif opcion == "Información general":

    st.subheader("Información General")

    buffer = []

    df.info(buf=buffer)

    import io

    s = io.StringIO()

    df.info(buf=s)

    st.text(s.getvalue())

# --------------------------
# Tipos de datos
# --------------------------

elif opcion == "Tipos de datos":

    tipos = pd.DataFrame({
        "Columna": df.columns,
        "Tipo de dato": df.dtypes.astype(str)
    })

    st.dataframe(tipos)

# --------------------------
# Estadísticas
# --------------------------

elif opcion == "Estadísticas":

    st.dataframe(df.describe())

# --------------------------
# Valores únicos
# --------------------------

elif opcion == "Valores únicos":

    unicos = pd.DataFrame({
        "Columna": df.columns,
        "Valores únicos": df.nunique()
    })

    st.dataframe(unicos)

# --------------------------
# Valores nulos
# --------------------------

elif opcion == "Valores nulos":

    nulos = pd.DataFrame({
        "Columna": df.columns,
        "Valores nulos": df.isnull().sum()
    })

    st.dataframe(nulos)

# --------------------------
# Dimensiones
# --------------------------

elif opcion == "Dimensiones":

    col1, col2 = st.columns(2)

    col1.metric("Filas", df.shape[0])

    col2.metric("Columnas", df.shape[1])

    st.write(df.shape)
    # ==========================================================
# LIMPIEZA DE DATOS
# ==========================================================

st.header("🧹 Limpieza de Datos")

opcion_limpieza = st.selectbox(
    "Seleccione una técnica de limpieza",
    (
        "Vista previa",
        "Eliminar duplicados",
        "Reemplazar valores nulos",
        "Corregir tipos de datos",
        "Renombrar columnas",
        "Eliminar Outliers",
        "Dataset limpio"
    )
)

# Copia del DataFrame
df_limpio = df.copy()

# ----------------------------------------------------------
# 1. Vista previa
# ----------------------------------------------------------

if opcion_limpieza == "Vista previa":

    st.subheader("Dataset Original")

    st.dataframe(df_limpio.head())

    st.write("Registros:", df_limpio.shape[0])

# ----------------------------------------------------------
# 2. Eliminar duplicados
# ----------------------------------------------------------

elif opcion_limpieza == "Eliminar duplicados":

    antes = len(df_limpio)

    df_limpio = df_limpio.drop_duplicates()

    despues = len(df_limpio)

    st.success("Duplicados eliminados correctamente.")

    st.write("Registros antes:", antes)

    st.write("Registros después:", despues)

    st.dataframe(df_limpio.head())

# ----------------------------------------------------------
# 3. Reemplazar valores nulos
# ----------------------------------------------------------

elif opcion_limpieza == "Reemplazar valores nulos":

    columnas_numericas = df_limpio.select_dtypes(include=np.number).columns

    columnas_texto = df_limpio.select_dtypes(include="object").columns

    # Reemplazar numéricos por la media
    for col in columnas_numericas:
        df_limpio[col] = df_limpio[col].fillna(df_limpio[col].mean())

    # Reemplazar texto por "Sin dato"
    for col in columnas_texto:
        df_limpio[col] = df_limpio[col].fillna("Sin dato")

    st.success("Valores nulos reemplazados.")

    st.dataframe(df_limpio.head())

# ----------------------------------------------------------
# 4. Corregir tipos de datos
# ----------------------------------------------------------

elif opcion_limpieza == "Corregir tipos de datos":

    df_limpio["price"] = df_limpio["price"].astype(float)

    df_limpio["stock"] = df_limpio["stock"].astype(int)

    df_limpio["rating"] = df_limpio["rating"].astype(float)

    tipos = pd.DataFrame({
        "Columna": df_limpio.columns,
        "Tipo": df_limpio.dtypes.astype(str)
    })

    st.success("Tipos de datos corregidos.")

    st.dataframe(tipos)

# ----------------------------------------------------------
# 5. Renombrar columnas
# ----------------------------------------------------------

elif opcion_limpieza == "Renombrar columnas":

    df_limpio = df_limpio.rename(columns={

        "title":"Producto",

        "price":"Precio",

        "rating":"Calificacion",

        "stock":"Stock",

        "category":"Categoria",

        "brand":"Marca",

        "discountPercentage":"Descuento"

    })

    st.success("Columnas renombradas.")

    st.dataframe(df_limpio.head())

# ----------------------------------------------------------
# 6. Eliminar Outliers
# ----------------------------------------------------------

elif opcion_limpieza == "Eliminar Outliers":

    Q1 = df_limpio["price"].quantile(0.25)

    Q3 = df_limpio["price"].quantile(0.75)

    IQR = Q3 - Q1

    inferior = Q1 - 1.5 * IQR

    superior = Q3 + 1.5 * IQR

    sin_outliers = df_limpio[
        (df_limpio["price"] >= inferior) &
        (df_limpio["price"] <= superior)
    ]

    st.success("Outliers eliminados utilizando el método IQR.")

    st.write("Antes:", len(df_limpio))

    st.write("Después:", len(sin_outliers))

    st.dataframe(sin_outliers.head())

# ----------------------------------------------------------
# 7. Dataset limpio
# ----------------------------------------------------------

elif opcion_limpieza == "Dataset limpio":

    df_limpio = df_limpio.drop_duplicates()

    columnas_numericas = df_limpio.select_dtypes(include=np.number).columns

    columnas_texto = df_limpio.select_dtypes(include="object").columns

    for col in columnas_numericas:
        df_limpio[col] = df_limpio[col].fillna(df_limpio[col].mean())

    for col in columnas_texto:
        df_limpio[col] = df_limpio[col].fillna("Sin dato")

    df_limpio = df_limpio.rename(columns={
        "title":"Producto",
        "price":"Precio",
        "rating":"Calificacion",
        "stock":"Stock",
        "category":"Categoria",
        "brand":"Marca",
        "discountPercentage":"Descuento"
    })

    st.success("Dataset limpio listo para utilizar.")

    st.dataframe(df_limpio)
    # ==========================================================
# TRANSFORMACIÓN DE DATOS
# ==========================================================

st.header("🔄 Transformación de Datos")

opcion_transformacion = st.selectbox(
    "Seleccione una transformación",
    (
        "Vista previa",
        "Crear nuevas columnas",
        "Agrupar por categoría",
        "Filtrar productos",
        "Ordenar datos",
        "Resumen final"
    )
)

# Copia del DataFrame
df_transformado = df.copy()

# ----------------------------------------------------------
# 1. Vista previa
# ----------------------------------------------------------

if opcion_transformacion == "Vista previa":

    st.subheader("Datos originales")

    st.dataframe(df_transformado.head())

# ----------------------------------------------------------
# 2. Crear nuevas columnas
# ----------------------------------------------------------

elif opcion_transformacion == "Crear nuevas columnas":

    # Precio con IVA
    df_transformado["Precio con IVA"] = df_transformado["price"] * 1.15

    # Precio con descuento
    df_transformado["Precio Final"] = (
    
        df_transformado["price"] -
        (df_transformado["price"] *
         df_transformado["discountPercentage"] / 100)
    )

    # Nivel de stock
    df_transformado["Nivel Stock"] = np.where(
        df_transformado["stock"] >= 100,
        "Alto",
        np.where(
            df_transformado["stock"] >= 50,
            "Medio",
            "Bajo"
        )
    )

    # Clasificación por precio
    df_transformado["Tipo Precio"] = pd.cut(
        df_transformado["price"],
        bins=[0,50,200,1000,10000],
        labels=["Económico","Medio","Premium","Lujo"]
    )

    st.success("Nuevas columnas creadas correctamente.")

    st.dataframe(
        df_transformado[
            [
                "title",
                "price",
                "Precio con IVA",
                "Precio Final",
                "Nivel Stock",
                "Tipo Precio"
            ]
        ]
    )

# ----------------------------------------------------------
# 3. Agrupar datos
# ----------------------------------------------------------

elif opcion_transformacion == "Agrupar por categoría":

    agrupado = (

        df_transformado

        .groupby("category")

        .agg(

            Cantidad=("id","count"),

            Precio_Promedio=("price","mean"),

            Stock_Total=("stock","sum")

        )

        .reset_index()

    )

    st.success("Datos agrupados correctamente.")

    st.dataframe(agrupado)

# ----------------------------------------------------------
# 4. Filtrar información
# ----------------------------------------------------------

elif opcion_transformacion == "Filtrar productos":

    categoria = st.selectbox(

        "Seleccione una categoría",

        sorted(df_transformado["category"].unique())

    )

    filtro = df_transformado[
        df_transformado["category"] == categoria
    ]

    st.write("Productos encontrados:", len(filtro))

    st.dataframe(filtro)

# ----------------------------------------------------------
# 5. Ordenar registros
# ----------------------------------------------------------

elif opcion_transformacion == "Ordenar datos":

    opcion = st.radio(

        "Ordenar por",

        (

            "Precio mayor a menor",

            "Precio menor a mayor",

            "Mayor calificación",

            "Mayor descuento"

        )

    )

    if opcion == "Precio mayor a menor":

        resultado = df_transformado.sort_values(

            by="price",

            ascending=False

        )

    elif opcion == "Precio menor a mayor":

        resultado = df_transformado.sort_values(

            by="price"

        )

    elif opcion == "Mayor calificación":

        resultado = df_transformado.sort_values(

            by="rating",

            ascending=False

        )

    else:

        resultado = df_transformado.sort_values(

            by="discountPercentage",

            ascending=False

        )

    st.dataframe(resultado)

# ----------------------------------------------------------
# 6. Resumen final
# ----------------------------------------------------------

elif opcion_transformacion == "Resumen final":

    df_transformado["Precio con IVA"] = df_transformado["price"] * 1.15

    df_transformado["Precio Final"] = (

        df_transformado["price"]

        -

        (

            df_transformado["price"]

            *

            df_transformado["discountPercentage"]

            /100

        )

    )

    resumen = pd.DataFrame({

        "Indicador":[

            "Productos",

            "Categorías",

            "Precio promedio",

            "Stock promedio"

        ],

        "Valor":[

            len(df_transformado),

            df_transformado["category"].nunique(),

            round(df_transformado["price"].mean(),2),

            round(df_transformado["stock"].mean(),2)

        ]

    })

    st.success("Transformación completada.")

    st.dataframe(resumen)

    st.dataframe(df_transformado.head())
    # ==========================================================
# VISUALIZACIÓN DE DATOS
# ==========================================================

st.header("📊 Visualización de Datos")

opcion_grafico = st.selectbox(
    "Seleccione un gráfico",
    (
        "Productos por categoría",
        "Distribución de precios",
        "Precio vs Calificación",
        "Top 10 productos más caros",
        "Stock por categoría",
        "Descuentos por categoría"
    )
)

# ==========================================================
# 1. Gráfico de Barras
# ==========================================================

if opcion_grafico == "Productos por categoría":

    categoria = df.groupby("category").size().reset_index(name="Cantidad")

    fig = px.bar(
        categoria,
        x="category",
        y="Cantidad",
        color="Cantidad",
        text="Cantidad",
        title="Cantidad de Productos por Categoría"
    )

    fig.update_layout(
        xaxis_title="Categoría",
        yaxis_title="Cantidad"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================================
# 2. Histograma
# ==========================================================

elif opcion_grafico == "Distribución de precios":

    fig = px.histogram(
        df,
        x="price",
        nbins=20,
        title="Distribución de Precios",
        color_discrete_sequence=["royalblue"]
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================================
# 3. Dispersión
# ==========================================================

elif opcion_grafico == "Precio vs Calificación":

    fig = px.scatter(
        df,
        x="price",
        y="rating",
        color="category",
        size="stock",
        hover_name="title",
        title="Relación entre Precio y Calificación"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================================
# 4. Top 10 Productos Más Caros
# ==========================================================

elif opcion_grafico == "Top 10 productos más caros":

    top = df.nlargest(10, "price")

    fig = px.bar(
        top,
        x="title",
        y="price",
        color="price",
        text="price",
        title="Top 10 Productos Más Caros"
    )

    fig.update_layout(xaxis_tickangle=-45)

    st.plotly_chart(fig, use_container_width=True)

# ==========================================================
# 5. Stock por Categoría
# ==========================================================

elif opcion_grafico == "Stock por categoría":

    stock = df.groupby("category")["stock"].sum().reset_index()

    fig = px.pie(
        stock,
        names="category",
        values="stock",
        title="Porcentaje de Stock por Categoría"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================================
# 6. Descuento Promedio
# ==========================================================

elif opcion_grafico == "Descuentos por categoría":

    descuento = (
        df.groupby("category")["discountPercentage"]
        .mean()
        .reset_index()
    )

    fig = px.line(
        descuento,
        x="category",
        y="discountPercentage",
        markers=True,
        title="Descuento Promedio por Categoría"
    )

    st.plotly_chart(fig, use_container_width=True)
    # ==========================================================
# EXPORTACIÓN DE DATOS
# ==========================================================

st.header("📤 Exportación de Datos")

# Crear una copia del DataFrame limpio
df_exportar = df.copy()

# Aplicar las mismas transformaciones 
for col in df_exportar.columns:
    if df_exportar[col].apply(lambda x: isinstance(x, list)).any():
        print(f"La columna '{col}' contiene listas")

        # Convertir listas en texto
        df_exportar[col] = df_exportar[col].apply(
            lambda x: ", ".join(map(str, x)) if isinstance(x, list) else x
        )

# Ahora sí eliminar duplicados
df_exportar = df_exportar.drop_duplicates()

columnas_numericas = df_exportar.select_dtypes(include=np.number).columns
columnas_texto = df_exportar.select_dtypes(include="object").columns

for col in columnas_numericas:
    df_exportar[col] = df_exportar[col].fillna(df_exportar[col].mean())

for col in columnas_texto:
    df_exportar[col] = df_exportar[col].fillna("Sin dato")

# Renombrar columnas
df_exportar = df_exportar.rename(columns={
    "title":"Producto",
    "price":"Precio",
    "rating":"Calificacion",
    "stock":"Stock",
    "category":"Categoria",
    "brand":"Marca",
    "discountPercentage":"Descuento"
})

st.success("El dataset está listo para exportarse.")

st.dataframe(df_exportar.head())

# -----------------------------
# Descargar CSV
# -----------------------------

csv = df_exportar.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Descargar CSV",
    data=csv,
    file_name="datos_limpios.csv",
    mime="text/csv"
)

# -----------------------------
# Descargar Excel
# -----------------------------

from io import BytesIO

buffer = BytesIO()

with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
    df_exportar.to_excel(writer, index=False, sheet_name="Productos")

st.download_button(
    label="📥 Descargar Excel",
    data=buffer.getvalue(),
    file_name="datos_limpios.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)