# Sistema Experto para el Triaje Diferencial de Patologías Infecciosas

Este proyecto consiste en el desarrollo de un **Agente Inteligente** diseñado para actuar como soporte en la toma de decisiones dentro de un centro de emergencias médicas. El sistema automatiza la clasificación de pacientes con sintomatología compatible con Dengue o COVID-19, aplicando principios de la IA Simbólica y Sistemas Expertos.

## 1. Arquitectura del Agente (Modelo PAMA)

El diseño del agente se fundamenta en el descriptor **PAMA**, que establece la relación funcional entre el entorno y la respuesta del sistema:

* **Percepción (P):** El agente recibe estímulos a través de sus sensores (interfaz de usuario), capturando datos sobre síntomas físicos (artralgia, disnea, sangrado) y antecedentes del ambiente (zonas de brote).
* **Acción (A):** Basándose en el razonamiento interno, el agente ejecuta una acción de clasificación (Alerta de patología) y emite protocolos de actuación inmediata (Actuadores).
* **Metas (M):** Optimizar los tiempos de respuesta en el triaje y garantizar el aislamiento preventivo de casos sospechosos.
* **Ambiente (A):** El sistema opera en un escenario dinámico de salud pública, específicamente modelado para la región de Corrientes.

## 2. Componentes del Sistema Experto

Siguiendo la arquitectura clásica de los Sistemas Expertos (SE), este artefacto de software integra:

1.  **Base de Conocimiento (BC):** Contiene el conocimiento permanente del dominio médico expresado en forma de reglas de producción y pesos de evidencia acumulada.
2.  **Memoria de Trabajo:** Almacena los datos del paciente actual (percepciones efímeras) que son procesados durante la sesión de inferencia.
3.  **Motor de Inferencia:** Es el componente que ejecuta el razonamiento. Utiliza una estrategia de encadenamiento para evaluar los hechos presentes en la memoria de trabajo contra las reglas de la BC, calculando un índice de confianza probabilístico.
4.  **Subsistema de Explicación:** Permite la trazabilidad del diagnóstico, mostrando al profesional de salud qué reglas específicas se activaron para llegar a la conclusión final.

## 3. Funcionamiento del Mecanismo de Inferencia

A diferencia de los sistemas puramente deterministas, este agente utiliza un **Enfoque Probabilístico**. Cada percepción tiene asignado un "Peso de Evidencia":

* **Evidencia Crítica:** Síntomas como el "Sangrado de mucosas" o la "Disnea" poseen un peso mayor, ya que son indicadores de alta especificidad para sus respectivas patologías.
* **Ajuste por Contexto:** El motor de inferencia incrementa la probabilidad de una patología si los datos epidemiológicos (ambiente) indican la presencia de un brote activo en la zona de residencia del paciente.

## 4. Implementación Técnica

El sistema ha sido desarrollado íntegramente en **Python**, utilizando el framework **Streamlit** para la creación de una interfaz de usuario que actúa como el nexo entre el experto humano y el motor de IA. La lógica del agente está desacoplada de la interfaz, permitiendo que la Base de Conocimiento pueda ser actualizada o expandida sin alterar el flujo de percepción-acción del sistema.

---
**Facultad de Ciencias Exactas y Naturales y Agrimensura (FACENA)** **Universidad Nacional del Nordeste** **Cátedra de Inteligencia Artificial - 2026**