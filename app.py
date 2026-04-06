import streamlit as st
import numpy as np
import joblib

# CONFIGURACIÓN DE PÁGINA
st.set_page_config(page_title="BIENESTARE", page_icon="🧠", layout="centered")

# Cargar modelo
modelo = joblib.load("modelo_bienestar.pkl")

# TÍTULO PRINCIPAL
st.markdown("<h1 style='text-align: center; color: #4CAF50;'>🧠 BIENESTAR</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align: center;'>Predice tu bienestar y mejora tu estilo de vida</h4>", unsafe_allow_html=True)

st.divider()

# INPUTS EN COLUMNAS
col1, col2, col3 = st.columns(3)

with col1:
    sueno = st.slider("😴 Sueño (horas)", 0, 10)

with col2:
    actividad = st.slider("🏃 Actividad", 0, 10)

with col3:
    estres = st.slider("😣 Estrés", 0, 10)

# FUNCIÓN DE PREDICCIÓN
def predecir(actividad, sueno, estres):
    actividad2 = actividad ** 2
    interaccion = actividad * sueno
    X = np.array([[actividad, sueno, estres, actividad2, interaccion]])
    return modelo.predict(X)[0]

st.divider()

# BOTÓN PRINCIPAL
if st.button("🔍 Evaluar mi bienestar"):

    resultado = predecir(actividad, sueno, estres)

    # 🔥 CONTROL DE RANGO
    resultado = max(0, min(resultado, 300))

    st.subheader("📊 Resultado")

    # BARRA VISUAL
    st.progress(int(resultado / 300))

    st.markdown(f"### 🧾 Bienestar estimado: **{resultado:.2f} / 300**")

    # ALERTAS
    if estres > 7:
        st.error("⚠️ Alto nivel de estrés detectado")

    # CONSEJOS
    st.subheader("💡 Recomendaciones personalizadas")

    if estres > 5:
        st.info("👉 Reduce el estrés: meditación, descanso o pausas activas")

    if sueno < 6:
        st.info("👉 Dormir más puede mejorar significativamente tu bienestar")

    if actividad < 5:
        st.info("👉 Incrementa tu actividad física diaria")

    if estres <= 5 and sueno >= 6 and actividad >= 5:
        st.success("✅ ¡Vas por buen camino! Mantén tus hábitos saludables")

st.divider()

# SIMULADOR
st.subheader("🧪 Simulador de mejoras")

nuevo_sueno = st.slider("¿Qué pasa si duermes más?", 0, 10, value=sueno)

if st.button("Simular cambio"):

    actual = predecir(actividad, sueno, estres)
    nuevo = predecir(actividad, nuevo_sueno, estres)

    actual = max(0, min(actual, 300))
    nuevo = max(0, min(nuevo, 300))

    diferencia = nuevo - actual

    st.write(f"🔹 Bienestar actual: {actual:.2f}")
    st.write(f"🔹 Nuevo bienestar: {nuevo:.2f}")

    if diferencia > 0:
        st.success(f"🎉 Mejorarías +{diferencia:.2f} puntos")
    else:
        st.warning("No hay mejora significativa")

st.divider()

# FOOTER
st.markdown("<center>Desarrollado con ❤️ fines de prueba</center>", unsafe_allow_html=True)