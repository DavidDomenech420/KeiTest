from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

print("1. Abriendo el navegador...")
driver = webdriver.Chrome()

print("2. Navegando a Saucedemo...")
driver.get("https://www.saucedemo.com")

usernameLogin= driver.find_element(By.ID, "user-name")
print("3. Escribimos en el input de username")
usernameLogin.send_keys("standard_user")

passwordLogin = driver.find_element(By.ID, "password")
print("4. Escribimos en el input de password")
passwordLogin.send_keys("secret_sauce")

loginButton = driver.find_element(By.ID, "login-button")
print("5. Hacemos click al boton Login")
loginButton.click()

tituloProducts = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.CLASS_NAME, "title"))
)
titleText = tituloProducts.text

assert titleText == "Products", f"Error: Se esperaba encontrar el texto Products, se ha encontrado en su lugar '{titleText}'"

botonAddCart = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.ID, "add-to-cart-sauce-labs-backpack"))
)
botonAddCart.click

print("Cerrando el navegador...")
driver.quit()