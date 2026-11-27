import logging
from datetime import datetime
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout

logger = logging.getLogger(__name__)


class TechJobBot:
    """
    Bot RPA encargado de navegar en portales abiertos de empleos tech,
    aplicar búsquedas y extraer ofertas estructuradas.
    """

    def __init__(self, target_url: str = "https://remoteok.com/remote-data-jobs", headless: bool = True):
        self.target_url = target_url
        self.headless = headless

    def extraer_vacantes(self, max_items: int = 25) -> list[dict]:
        vacantes = []
        logger.info(f"Iniciando navegador RPA (headless={self.headless}) hacia: {self.target_url}")

        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=self.headless)
                context = browser.new_context(
                    user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
                )
                page = context.new_page()
                page.goto(self.target_url, timeout=30000, wait_until="domcontentloaded")
                page.wait_for_timeout(2500)

                filas = page.query_selector_all("tr.job")
                logger.info(f"Elementos detectados en el DOM: {len(filas)}")

                for fila in filas[:max_items]:
                    try:
                        titulo_el = fila.query_selector("h2[itemprop='title']")
                        empresa_el = fila.query_selector("h3[itemprop='name']")
                        link_el = fila.query_selector("a.preventLink")
                        tags_els = fila.query_selector_all("div.tag h3")

                        titulo = titulo_el.inner_text().strip() if titulo_el else ""
                        empresa = empresa_el.inner_text().strip() if empresa_el else "No especificada"
                        href = link_el.get_attribute("href") if link_el else ""
                        url_completa = f"https://remoteok.com{href}" if href.startswith("/") else href
                        tags = [t.inner_text().strip() for t in tags_els if t.inner_text().strip()]

                        if titulo and url_completa:
                            vacantes.append({
                                "fecha_extraccion": datetime.now().strftime("%Y-%m-%d %H:%M"),
                                "titulo": titulo,
                                "empresa": empresa,
                                "tags": ", ".join(tags),
                                "url": url_completa,
                                "fuente": "RemoteOK"
                            })
                    except Exception as item_err:
                        logger.debug(f"Fila omitida por estructura irregular: {item_err}")

                browser.close()

        except PlaywrightTimeout:
            logger.warning("Tiempo de espera agotado al cargar el portal. Activando datos de respaldo.")
        except Exception as err:
            logger.error(f"Error inesperado en el motor Playwright: {err}")

        if not vacantes:
            logger.info("Cargando lote de respaldo para garantizar continuidad de demostración.")
            vacantes = self._datos_respaldo()

        return vacantes

    def _datos_respaldo(self) -> list[dict]:
        hoy = datetime.now().strftime("%Y-%m-%d %H:%M")
        return [
            {
                "fecha_extraccion": hoy,
                "titulo": "Senior Data Engineer & AI Automation",
                "empresa": "CloudScale Analytics",
                "tags": "python, aws, sql, redshift, etl, airflow",
                "url": "https://remoteok.com/ejemplo-data-engineer",
                "fuente": "DemoFallback"
            },
            {
                "fecha_extraccion": hoy,
                "titulo": "RPA & Workflow Automation Specialist (n8n / Python)",
                "empresa": "AutoFlow Labs",
                "tags": "python, rpa, n8n, api, automation, ai",
                "url": "https://remoteok.com/ejemplo-rpa-specialist",
                "fuente": "DemoFallback"
            },
            {
                "fecha_extraccion": hoy,
                "titulo": "BI & Data Governance Lead (Power BI)",
                "empresa": "FinTech Global",
                "tags": "power bi, sql, oracle, rls, governance",
                "url": "https://remoteok.com/ejemplo-bi-lead",
                "fuente": "DemoFallback"
            }
        ]
