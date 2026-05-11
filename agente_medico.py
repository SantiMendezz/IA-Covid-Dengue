import streamlit as st

# Configuración de interfaz con un estilo más "Dashboard Clínico"
st.set_page_config(page_title="Monitor de Triaje Inteligente", layout="wide")

class AgenteDiferencial:
    """
    Agente basado en el modelo PAMA.
    Implementa f:P* -> A mediante un sistema de pesos por evidencia.
    """
    def __init__(self):
        # Base de Conocimiento Permanente (Reglas de validez general)
        self.pesos_dengue = {
            'dolor_articular': 25, 'manchas_piel': 20, 'sangrado_encias': 40,
            'nauseas': 10, 'antecedente_zona': 30
        }
        self.pesos_covid = {
            'disnea': 35, 'fatiga_extrema': 20, 'dolor_garganta': 15,
            'congestion': 10, 'contacto_estrecho': 40
        }

    def inferencia_probabilistica(self, percepciones):
        # Memoria de trabajo: Datos efímeros del paciente actual
        p_dengue = 0
        p_covid = 0
        reglas_activas = []

        # Procesamiento de la Base de Conocimiento
        for sintoma, valor in percepciones.items():
            if valor:
                if sintoma in self.pesos_dengue:
                    p_dengue += self.pesos_dengue[sintoma]
                    reglas_activas.append(f"Evidencia Dengue: {sintoma.replace('_', ' ').title()}")
                if sintoma in self.pesos_covid:
                    p_covid += self.pesos_covid[sintoma]
                    reglas_activas.append(f"Evidencia COVID: {sintoma.replace('_', ' ').title()}")

        # Lógica de Decisión (Acción del Agente)
        total = p_dengue + p_covid
        if total == 0:
            return "Estable", 0, "Sin riesgo detectado.", []

        confianza = (max(p_dengue, p_covid) / (p_dengue + p_covid)) * 100
        
        if p_dengue > p_covid:
            return "ALERTA: DENGUE", confianza, "Priorizar hidratación y monitoreo de plaquetas.", reglas_activas
        else:
            return "ALERTA: COVID-19", confianza, "Priorizar oxigenación y aislamiento preventivo.", reglas_activas

# --- INTERFAZ DE USUARIO ORIGINAL ---
st.title("🛡️ Sistema Experto")
st.markdown("---")

# Organización de Sensores en un Panel Centralizado (No en sidebar para variar)
st.subheader("📥 Registro de Percepciones (Sensores)")
col1, col2, col3 = st.columns(3)

with col1:
    st.write("**Manifestaciones Cutáneas/Óseas**")
    da = st.toggle("Dolores articulares (Artralgia)")
    mp = st.toggle("Manchas rojas en piel")
    se = st.toggle("Sangrado de mucosas/encías")

with col2:
    st.write("**Manifestaciones Respiratorias**")
    di = st.toggle("Dificultad respiratoria (Disnea)")
    dg = st.toggle("Inflamación de garganta")
    co = st.toggle("Congestión nasal severa")

with col3:
    st.write("**Factores de Contexto (Ambiente)**")
    az = st.toggle("Residencia en zona de brote")
    ce = st.toggle("Contacto con infectado")
    fe = st.toggle("Fatiga extrema o postración")

# Ejecución del Actuador
percepciones = {
    'dolor_articular': da, 'manchas_piel': mp, 'sangrado_encias': se,
    'disnea': di, 'dolor_garganta': dg, 'congestion': co,
    'antecedente_zona': az, 'contacto_estrecho': ce, 'fatiga_extrema': fe
}

if st.button("PROCESAR DIAGNÓSTICO"):
    agente = AgenteDiferencial()
    diagnostico, seguridad, accion, reglas = agente.inferencia_probabilistica(percepciones)
    
    st.markdown("---")
    c_res1, c_res2 = st.columns([2, 1])
    
    with c_res1:
        st.subheader("🩺 Conclusión del Agente")
        if "DENGUE" in diagnostico:
            st.error(diagnostico)
        else:
            st.warning(diagnostico)
        st.info(f"**Acción recomendada:** {accion}")
    
    with c_res2:
        st.subheader("📊 Fiabilidad")
        st.metric("Índice de Confianza", f"{seguridad:.1f}%")
        
    with st.expander("🔍 Trazabilidad de la Inferencia (Subsistema de Explicación)"):
        st.write("El agente activó las siguientes reglas de su Base de Conocimiento:")
        for r in reglas:
            st.write(f"- {r}")

st.sidebar.image("https://cdn-icons-png.flaticon.com/512/2785/2785482.png", width=100)
st.sidebar.info("Agente basado en IA Simbólica - FACENA UNNE")