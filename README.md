# 🤖 Python RPA Job Radar — Automatización Web & Scoring de Vacantes

Bot de **Automatización Robótica de Procesos (RPA)** desarrollado en **Python** con **Playwright** que navega de forma autónoma en portales abiertos de empleo tecnológico, extrae ofertas relevantes, calcula un puntaje de afinidad contra un stack técnico objetivo y genera reportes ejecutivos en **Excel (`.xlsx`)** con control histórico de duplicados.

---

## 🏗️ Flujo de Automatización

~~~mermaid
flowchart LR
    A[Playwright Browser Engine] -->|Extracción DOM + Manejo Timeouts| B[Parser Estructurado]
    B -->|Pandas: Deduplicación & Scoring| C[Ranking de Afinidad %]
    C -->|Control Histórico CSV| D{¿Vacante Nueva?}
    D -->|Sí| E[Exportación Multi-Hoja Excel .xlsx]
    D -->|No| F[Omitir Duplicado]
~~~

## 🛠️ Instalación y Ejecución

~~~bash
# 1. Clonar el repositorio (o descargar el ZIP desde GitHub)
git clone [https://github.com/CarlosVanegas427/python-rpa-job-radar.git](https://github.com/CarlosVanegas427/python-rpa-job-radar.git)
cd python-rpa-job-radar

# 2. Instalar dependencias y binarios de Chromium
# En Windows (usando el lanzador py):
py -m pip install -r requirements.txt
py -m playwright install chromium

# En Linux / Mac (o Windows con Python en PATH):
# pip install -r requirements.txt
# playwright install chromium

# 3. Ejecutar el bot RPA
py main.py
~~~

---

## 👨‍💻 Autor

**Carlos Fernando Vanegas Alfonso**  
*Ingeniero de Datos & Especialista en Automatización e Inteligencia Artificial*  
[LinkedIn](https://www.linkedin.com/in/carlos-vanegas-0a2897218/) | [GitHub](https://github.com/CarlosVanegas427)



