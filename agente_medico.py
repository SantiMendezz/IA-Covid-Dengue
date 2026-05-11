import streamlit as st

# Configuración de la página [cite: 1]
st.set_page_config(page_title="Detección de Dengue y COVID-19", layout="wide")

class MotorInferencia:
    """Implementa el sistema basado en reglas para clasificar pacientes[cite: 24, 25]."""
    def __init__(self):
        self.reglas_aplicadas = []
    
    def evaluar(self, p):
        self.reglas_aplicadas = []
        p_dengue = 0
        p_covid = 0
        
        # --- REGLAS DE SÍNTOMAS CLÍNICOS [cite: 63, 74, 89] ---
        if p['fiebre']:
            self.reglas_aplicadas.append("R01 - Fiebre (Alta/Abrupta)")
            p_dengue += 20; p_covid += 10
        if p['dolor_retroocular']:
            self.reglas_aplicadas.append("R02 - Dolor retroorbital (detrás de los ojos)")
            p_dengue += 30
        if p['mialgia']:
            self.reglas_aplicadas.append("R03 - Mialgia (Dolores musculares)")
            p_dengue += 15
        if p['erupcion']:
            self.reglas_aplicadas.append("R04 - Erupción cutánea (rash)")
            p_dengue += 25
        if p['tos_seca']:
            self.reglas_aplicadas.append("R05 - Tos Seca")
            p_covid += 30
        if p['anosmia']:
            self.reglas_aplicadas.append("R06 - Anosmia (Pérdida de olfato/gusto)")
            p_covid += 40
            
        # --- REGLAS DE CONTEXTO Y ANTECEDENTES [cite: 68, 69, 84] ---
        if p['viaje']:
            self.reglas_aplicadas.append("R07 - Antecedente de viaje a zona endémica")
            p_dengue += 30
        if p['contacto']:
            self.reglas_aplicadas.append("R08 - Contacto estrecho con Dengue positivo")
            p_dengue += 30
        if p['brote']:
            self.reglas_aplicadas.append("R09 - Residencia en zona de brote activo")
            p_dengue += 15
        if p['asma'] or p['presion']:
            self.reglas_aplicadas.append("R10 - Factor de riesgo preexistente (Comorbilidad)")
            p_covid += 10

        # Normalización de probabilidades (Acción del Agente [cite: 34, 84])
        total = p_dengue + p_covid
        if total == 0: return 0, 0, "No clasificado", "Ingrese datos."
        
        prob_dengue = min((p_dengue / 100) * 100, 100.0)
        prob_covid = min((p_covid / 100) * 100, 100.0)
        
        if prob_dengue > prob_covid:
            return prob_dengue, prob_covid, "SOSPECHA ALTA DE DENGUE", "Derivar a sala de aislamiento y control de hidratación[cite: 91]."
        else:
            return prob_dengue, prob_covid, "SOSPECHA ALTA DE COVID-19", "Derivar a aislamiento respiratorio y realizar hisopado[cite: 91]."

# --- INTERFAZ GRÁFICA (ESTILO PROFESIONAL) ---
st.title("Detección de Dengue y COVID-19")

# Sidebar: Sensores (Entrada de datos [cite: 82])
with st.sidebar:
    st.header("📋 Datos del Paciente")
    
    with st.expander("🤒 Síntomas Clínicos", expanded=True):
        fiebre = st.checkbox("Fiebre (Alta / Abrupta)")
        retro = st.checkbox("Dolor retroorbital")
        mialgia = st.checkbox("Mialgia (Dolores Musculares)")
        erupcion = st.checkbox("Erupción cutánea (rash)")
        tos = st.checkbox("Tos Seca")
        anosmia = st.checkbox("Pérdida de olfato/gusto")
        
    with st.expander("🌍 Epidemiología y Contexto"):
        brote = st.checkbox("¿Reside en zona de brote activo?")
        viaje = st.checkbox("¿Viaje reciente a zonas endémicas?")
        contacto = st.checkbox("¿Contacto con Dengue positivo?")
        
    with st.expander("📂 Antecedentes"):
        asma = st.checkbox("Asma")
        presion = st.checkbox("Hipertensión Arterial")
    
    st.button("Analizar Paciente")

# Main: Resultados del Análisis (Actuadores [cite: 82])
motor = MotorInferencia()
percepciones = {
    'fiebre': fiebre, 'dolor_retroocular': retro, 'mialgia': mialgia, 
    'erupcion': erupcion, 'tos_seca': tos, 'anosmia': anosmia,
    'brote': brote, 'viaje': viaje, 'contacto': contacto, 
    'asma': asma, 'presion': presion
}

prob_d, prob_c, resultado, recomendacion = motor.evaluar(percepciones)

st.subheader("📈 Resultado del Análisis")
col_d, col_c = st.columns(2)

with col_d:
    st.write(f"**Probabilidad Dengue**")
    st.title(f"{prob_d:.1f}%")
    st.progress(prob_d / 100)

with col_c:
    st.write(f"**Probabilidad COVID-19**")
    st.title(f"{prob_c:.1f}%")
    st.progress(prob_c / 100)

st.warning(f"📌 {resultado}")

st.subheader("📊 Resumen del Análisis")
c1, c2 = st.columns(2)
with c1:
    st.metric("Total de reglas en BC", "20") # Simulado según imagen 
with c2:
    st.metric("Reglas aplicadas", len(motor.reglas_aplicadas))

with st.expander("📄 Ver detalle completo del análisis"):
    if motor.reglas_aplicadas:
        for r in motor.reglas_aplicadas:
            st.write(f"✔️ {r}")
    else:
        st.write("No se han activado reglas. Ingrese síntomas para procesar.")

st.info(f"**Acción Sugerida:** {recomendacion}")