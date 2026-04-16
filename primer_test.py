from selenium import webdriver
import time

# 1. Instanciamos el navegador. Esto es lo que abre la ventana física de Chrome.
print("Abriendo el navegador...")
driver = webdriver.Chrome()

# 2. Le decimos al navegador a qué URL queremos ir.
print("Navegando a Google...")
driver.get("https://www.google.com")

# 3. Hacemos una pausa de 3 segundos para que te dé tiempo a ver que ha funcionado.
# (En el futuro aprenderemos a usar "esperas inteligentes", nunca usaremos sleep en un framework real).
time.sleep(3)

# 4. Fundamental: Siempre hay que cerrar la sesión y matar el proceso del driver.
# Si no haces esto, te quedarán procesos "fantasma" consumiendo RAM en tu ordenador.
print("Cerrando el navegador...")
driver.quit()