import pytest
import logging
import os
from selenium import webdriver
from pytest_html import extras
from pytest_metadata.plugin import metadata_key

TEST_STATS = {"total": 0, "passed": 0}

def pytest_configure(config):
    TEST_STATS["total"] = 0
    TEST_STATS["passed"] = 0

    # Oculta la tabla "Environment" del reporte html.
    if hasattr(config, "_metadata"):
        config._metadata.clear()
    if hasattr(config, "stash"):
        config.stash[metadata_key] = {}

def pytest_html_results_summary(prefix, summary, postfix):
    total = TEST_STATS["total"]
    passed = TEST_STATS["passed"]
    porcentaje = int((passed / total) * 100) if total else 0

    donut_html = f"""
    <div style="display:flex; align-items:center; gap:16px; margin:12px 0 20px 0; padding:14px 16px; background:#ffffff; border:1px solid #e5e7eb; border-radius:12px; box-shadow:0 6px 18px rgba(15, 23, 42, 0.08);">
      <div style="width:88px; height:88px; border-radius:50%; background:conic-gradient(#16a34a 0% {porcentaje}%, #e5e7eb {porcentaje}% 100%); display:flex; align-items:center; justify-content:center;">
        <div style="width:64px; height:64px; border-radius:50%; background:#fff; display:flex; align-items:center; justify-content:center; font-weight:700; color:#0f172a; font-size:16px;">
          {porcentaje}%
        </div>
      </div>
      <div>
        <div style="font-weight:700; color:#0f172a; font-size:16px;">Tasa de exito</div>
        <div style="color:#6b7280; margin-top:4px;">{passed} de {total} tests pasaron</div>
      </div>
    </div>
    """

    prefix.clear()
    prefix.append(donut_html)
    summary.clear()
    postfix.clear()

def pytest_html_results_table_header(cells):
    # Eliminamos columna "Links".
    if cells:
        cells.pop()

def pytest_html_results_table_row(report, cells):
    # Eliminamos columna "Links".
    if cells:
        cells.pop()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_logreport(report):
    yield
    if report.when == "call":
        TEST_STATS["total"] += 1
        if report.passed:
            TEST_STATS["passed"] += 1

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)

    extras_list = getattr(rep, "extras", [])

    if rep.when == "call":
        # Dejamos solo la seccion de logging dentro del reporte HTML.
        rep.sections = [
            section for section in rep.sections
            if "captured log" in section[0].lower()
        ]

        xfail = hasattr(rep, "wasxfail")
        if (rep.skipped and xfail) or (rep.failed and not xfail):
            driver = getattr(item, "driver", None)
            if driver:
                captura_b64 = driver.get_screenshot_as_base64()
                html_img = (
                    '<div class="extra">'
                    '<strong style="color:#dc2626;">Evidencia de fallo</strong><br>'
                    '<small style="color:#6b7280;">Haz click para desplegar la captura</small>'
                    '<details style="margin-top:8px;">'
                    '<summary style="cursor:pointer; font-weight:600; color:#2563eb;">Ver captura</summary>'
                    f'<img src="data:image/png;base64,{captura_b64}" '
                    'style="margin-top:10px; width:100%; max-width:850px; border:1px solid #d1d5db; border-radius:8px; box-shadow:0 6px 20px rgba(0,0,0,.12);" '
                    'onclick="window.open(this.src)"/>'
                    '</details>'
                    "</div>"
                )
                extras_list.append(extras.html(html_img))

            # Reducimos el detalle tecnico del fallo para dejar
            # el reporte enfocado en logs + captura.
            rep.longrepr = "Fallo del test. Revisa los logs y la captura adjunta."

        rep.extras = extras_list

# Configuración del título del reporte
def pytest_html_report_title(report):
    report.title = "Reporte de Automatización - KeiTest"

# autouse=True hace que se ejecute en todos los tests sin tener que llamarla
@pytest.fixture(scope="function", autouse=True)
def test_banner(request):
    nombre_test = request.node.name.upper()
    logging.info("=" * 80)
    logging.info(f"INICIANDO TEST CASE: {nombre_test}")
    logging.info("=" * 80)
    
    yield 
    
    logging.info("=" * 80)
    logging.info(f"FIN DEL TEST CASE: {nombre_test}")
    logging.info("=" * 80 + "\n")

@pytest.fixture(scope="function")
def driver(request):
    options = webdriver.ChromeOptions()
    _driver = webdriver.Chrome(options=options)
    _driver.maximize_window()
    
    _driver.step_counter = 1 

    request.node.driver = _driver

    yield _driver
    # --- TEARDOWN ---
    # Verificamos si el test ha fallado
    # 'request.node' es el test que se acaba de ejecutar
    report = getattr(request.node, "rep_call", None)
    
    if report and report.failed:
        logging.error(f"[FALLO] El test {request.node.name} ha fallado.")
        
        # Creamos la carpeta de capturas si no existe
        if not os.path.exists("logs/screenshots"):
            os.makedirs("logs/screenshots")
            
        screenshot_path = f"logs/screenshots/{request.node.name}.png"
        _driver.save_screenshot(screenshot_path)
        logging.info(f"  -> [EVIDENCIA] Captura guardada en: {screenshot_path}")

    logging.info("[TEARDOWN] Cerrando navegador.")
    _driver.quit()