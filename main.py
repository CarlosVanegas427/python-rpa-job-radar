import logging
from src.bot_scraper import TechJobBot
from src.analyzer import JobAffinityAnalyzer
from src.exporter import ReportExporter

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s"
)

STACK_OBJETIVO = [
    "python", "aws", "sql", "redshift", "oracle",
    "power bi", "n8n", "rpa", "ai", "automation", "etl"
]


def ejecutar_rpa():
    bot = TechJobBot(target_url="https://remoteok.com/remote-data-jobs", headless=True)
    vacantes_crudas = bot.extraer_vacantes(max_items=30)

    analyzer = JobAffinityAnalyzer(target_skills=STACK_OBJETIVO)
    df_evaluado = analyzer.calcular_afinidad(vacantes_crudas)

    exporter = ReportExporter(output_dir="output")
    exporter.exportar_nuevas(df_evaluado)


if __name__ == "__main__":
    ejecutar_rpa()
