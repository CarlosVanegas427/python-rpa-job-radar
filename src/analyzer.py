import logging
import pandas as pd

logger = logging.getLogger(__name__)


class JobAffinityAnalyzer:
    """Evalúa la afinidad de cada vacante contra el stack técnico objetivo."""

    def __init__(self, target_skills: list[str]):
        self.target_skills = [s.lower().strip() for s in target_skills]

    def calcular_afinidad(self, vacantes: list[dict]) -> pd.DataFrame:
        if not vacantes:
            return pd.DataFrame()

        df = pd.DataFrame(vacantes)
        df = df.drop_duplicates(subset=["url"]).copy()

        def evaluar_fila(row):
            texto_busqueda = f"{row['titulo']} {row['tags']}".lower()
            coincidencias = [skill for skill in self.target_skills if skill in texto_busqueda]
            puntaje = min(100, round((len(coincidencias) / max(len(self.target_skills), 1)) * 100 * 2.2, 1))
            return pd.Series([", ".join(coincidencias), puntaje])

        df[["skills_detectadas", "score_afinidad_pct"]] = df.apply(evaluar_fila, axis=1)
        df = df.sort_values(by="score_afinidad_pct", ascending=False).reset_index(drop=True)

        logger.info(f"Análisis completado: {len(df)} vacantes únicas evaluadas.")
        return df
