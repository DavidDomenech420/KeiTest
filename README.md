# KeiTest

Base de automatización de pruebas UI construida con `pytest` y `Selenium WebDriver`. El proyecto está preparado para ejecutar pruebas funcionales sobre navegador Chrome, registrar cada paso de la ejecución, generar evidencias visuales cuando ocurre un fallo y producir un reporte HTML final con un formato más amigable para revisión.

## Qué hace esta base de tests

Esta base sirve como punto de partida para crear suites de pruebas end-to-end o funcionales sobre aplicaciones web. Su propósito principal es ofrecer una estructura mínima pero útil para:

- ejecutar tests con `pytest`;
- abrir y cerrar automáticamente el navegador en cada prueba;
- centralizar acciones comunes de Selenium en una clase de utilidades reutilizable;
- registrar en logs los pasos funcionales que va realizando cada caso de prueba;
- guardar capturas de pantalla cuando un test falla;
- generar un reporte HTML autocontenido con resumen visual del resultado.

En otras palabras, no es solo un conjunto de tests: es una plantilla de trabajo para empezar a automatizar de forma ordenada, con trazabilidad y evidencias.

## Estructura del proyecto

La estructura actual del repositorio es la siguiente:

```text
KeiTest/
├─ .vscode/
│  └─ settings.json
├─ pages/
│  └─ __init__.py
├─ reports/
│  └─ custom_report.css
├─ tests/
│  └─ __init__.py
├─ utils/
│  └─ utils.py
├─ conftest.py
├─ pytest.ini
└─ README.md
```

## Explicación de los ficheros

### `conftest.py`

Es el archivo principal de configuración de `pytest` para este framework. Aquí se define la lógica compartida que afecta a todos los tests:

- reinicia y calcula estadísticas globales de ejecución;
- personaliza el reporte HTML;
- elimina información de entorno del reporte;
- añade un resumen visual con porcentaje de éxito;
- elimina columnas que no interesan del reporte;
- conserva solo la sección de logs en el detalle del fallo;
- adjunta una captura de pantalla en base64 al reporte cuando una prueba falla;
- cambia el título del reporte;
- registra en logs el inicio y fin de cada test;
- crea el fixture `driver`, que abre Chrome, maximiza la ventana y cierra el navegador al terminar.

También guarda una captura adicional en `logs/screenshots/` cuando el test falla durante la ejecución.

### `pytest.ini`

Contiene la configuración global de `pytest`:

- activa la ejecución verbosa;
- genera el archivo `reporte_final.html`;
- hace que el reporte sea autocontenido;
- aplica el CSS personalizado de `reports/custom_report.css`;
- configura el logging en consola;
- configura el logging en archivo en `logs/ejecucion.log`.

Este archivo define el comportamiento estándar de cada ejecución, por lo que normalmente no hace falta pasar muchos parámetros por línea de comandos.

### `utils/utils.py`

Incluye la clase `Utils`, que encapsula acciones frecuentes sobre la interfaz usando Selenium. Su objetivo es evitar repetir código y dejar los tests más legibles.

Entre las acciones disponibles se encuentran:

- `do_click`
- `do_double_click`
- `do_right_click`
- `do_hover`
- `do_drag_and_drop`
- `do_drag_by_offset`
- `do_send_keys`
- `do_clear`
- `get_text`
- `is_visible`
- `force_wait`

Cada método:

- registra el paso en los logs;
- usa esperas explícitas con `WebDriverWait`;
- reintenta varias veces ante errores comunes de interacción;
- lanza una excepción clara cuando la acción no puede completarse.

Esto convierte a `Utils` en la base operativa para construir Page Objects o helpers más específicos del negocio.

### `tests/`

Es la carpeta destinada a los casos de prueba. Actualmente actúa como contenedor principal de los tests automatizados.

Aquí deberían vivir los archivos con nombre tipo:

- `test_login.py`
- `test_checkout.py`
- `test_registro.py`

Cada archivo puede contener uno o varios escenarios validados con `pytest`.

### `pages/`

Es la carpeta reservada para implementar Page Objects. Aunque ahora solo contiene el `__init__.py`, su propósito natural es alojar clases que representen pantallas o secciones de la aplicación.

Ejemplo esperado:

- `login_page.py`
- `home_page.py`
- `users_page.py`

Este enfoque ayuda a separar:

- la lógica de interacción con la UI;
- la definición de selectores;
- los propios tests.

### `reports/custom_report.css`

Personaliza la apariencia del reporte HTML generado por `pytest-html`. Mejora la legibilidad visual del reporte, cambia colores, tablas, estilos de logs y oculta la sección de entorno.

### `.vscode/settings.json`

Configura Visual Studio Code/Cursor para trabajar con `pytest` como framework de testing por defecto, apuntando a la carpeta `tests`.

### `.gitignore`

Evita versionar archivos temporales típicos de Python, como `venv/`, `__pycache__/` y `*.pyc`.

## Requisitos para poder usar el proyecto

Para ejecutar esta base necesitas tener instalado lo siguiente:

### Software

- `Python 3.10+` recomendado;
- `Google Chrome`;
- acceso a `pip` para instalar dependencias.

### WebDriver

La creación del navegador se hace con:

```python
webdriver.Chrome()
```

En versiones actuales de Selenium, esto suele resolverse automáticamente mediante Selenium Manager si Chrome está instalado y el entorno tiene acceso para resolver el driver. Aun así, para evitar problemas debes asegurarte de que:

- Chrome esté instalado;
- la versión de Chrome sea compatible;
- el entorno permita descargar o localizar el driver correspondiente.

Si en tu máquina no funciona la resolución automática del driver, tendrás que configurar manualmente ChromeDriver.

### Carpetas de salida

Durante la ejecución se generan o utilizan estas rutas:

- `reporte_final.html`
- `logs/ejecucion.log`
- `logs/screenshots/`

Si la carpeta `logs/` no existe, conviene crearla antes de la primera ejecución para evitar incidencias con el archivo de log.

## Cómo empezar a trabajar

### 1. Clonar el repositorio

```bash
git clone <URL_DEL_REPOSITORIO>
cd KeiTest
```

### 2. Crear y activar un entorno virtual

En Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar las dependencias

```bash
pip install pytest selenium pytest-html pytest-metadata
```

### 4. Preparar carpetas de trabajo

```bash
mkdir logs
mkdir logs\screenshots
```

### 5. Crear tus Page Objects

Dentro de `pages/` crea clases que representen las pantallas que vas a automatizar. Lo recomendable es que cada página:

- defina sus localizadores;
- reciba `driver` en el constructor;
- utilice `Utils` para realizar acciones comunes.

### 6. Crear tus casos de prueba

Dentro de `tests/` crea archivos `test_*.py`. Los tests pueden consumir directamente el fixture `driver` definido en `conftest.py`.

Flujo típico:

1. `pytest` inicia el test.
2. El fixture `driver` abre Chrome.
3. El test interactúa con la aplicación.
4. Se registran los pasos en consola y en archivo.
5. Si falla, se adjunta una captura al reporte y se guarda una evidencia en disco.
6. El navegador se cierra al final.

### 7. Ejecutar la suite

Para lanzar todos los tests:

```bash
pytest
```

Para ejecutar un archivo concreto:

```bash
pytest tests/test_login.py
```

Para ejecutar un test específico:

```bash
pytest tests/test_login.py -k "nombre_del_test"
```

## Resultado de la ejecución

Después de ejecutar la suite tendrás, como mínimo:

- logs en consola;
- logs persistidos en `logs/ejecucion.log`;
- capturas de pantalla de fallos en `logs/screenshots/`;
- un reporte HTML final en `reporte_final.html`.

El reporte está orientado a revisión funcional rápida:

- muestra el porcentaje de éxito;
- presenta tabla de resultados;
- conserva los logs relevantes;
- añade captura incrustada cuando una prueba falla.

## Forma recomendada de trabajar

Para mantener el proyecto ordenado, lo ideal es seguir esta dinámica:

1. crear o actualizar Page Objects en `pages/`;
2. reutilizar `Utils` para acciones repetidas;
3. escribir escenarios en `tests/`;
4. ejecutar `pytest`;
5. revisar `reporte_final.html` y `logs/ejecucion.log`;
6. corregir localizadores, flujos o datos de prueba según el resultado.

## Mejoras recomendables a futuro

Aunque la base ya es funcional, hay varias mejoras que encajan muy bien con este proyecto:

- incorporar variables de entorno para URLs, usuarios y contraseñas;
- separar datos de prueba del código;
- añadir markers de `pytest` para agrupar suites;
- permitir ejecución en modo headless;
- parametrizar navegador y entorno;
- integrar la ejecución en CI/CD.

## Resumen

`KeiTest` es una base de automatización web con `pytest` + `Selenium` enfocada en productividad, trazabilidad y evidencia de ejecución. Proporciona fixtures reutilizables, utilidades de interacción, logging detallado y un reporte HTML claro para analizar resultados. A partir de esta base puedes construir una suite de pruebas mantenible y escalable para cualquier aplicación web.
