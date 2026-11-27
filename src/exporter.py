import os
import logging
import pandas as pd

logger = logging.getLogger(__name__)


class ReportExporter:
    """Gestiona la persistencia histórica para evitar duplicados y exporta reportes Excel."""

    def __init__(self, output_dir: str = "output"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)
        self.historico_path = os.path.join(self.output_dir, "historico_vacantes.csv")
        self.excel_path = os.path.join(self.output_dir, "radar_vacantes_top.xlsx")

    def exportar_nuevas(self, df_actual: pd.DataFrame) -> pd.DataFrame:
        if df_actual.empty:
            logger.warning("No hay datos para exportar.")
            return df_actual

        if os.path.exists(self.historico_path):
            df_hist = pd.read_csv(self.historico_path)
            urls_vistas = set(df_hist["url"].dropna().tolist())
            df_nuevas = df_actual[~df_actual["url"].isin(urls_vistas)].copy()
        else:
            df_hist = pd.DataFrame()
            df_nuevas = df_actual.copy()

        if df_nuevas.empty:
            logger.info("Sin vacantes nuevas respecto a ejecuciones anteriores.")
            return df_nuevas

        # Actualizar histórico acumulado
        df_consolidado = pd.concat([df_hist, df_nuevas], ignore_index=True)
        df_consolidado.to_csv(self.historico_path, index=False, encoding="utf-8-sig")

        # Exportar reporte ejecutivo de nuevas ofertas a Excel
        with pd.ExcelWriter(self.excel_path, engine="openpyxl") as writer:
            df_nuevas.to_excel(writer, sheet_name="Nuevas_Ofertas", index=False)
            df_consolidado.sort_values(by="score_afinidad_pct", ascending=False).to_excel(
                writer, sheet_name="Historico_Completo", index=False
            )

        logger.info(f"Se exportaron {len(df_nuevas)} vacantes nuevas en: {self.excel_path}")
        return df_nuevas
