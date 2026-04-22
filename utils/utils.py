from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementNotInteractableException, TimeoutException, ElementClickInterceptedException
from selenium.webdriver import ActionChains
import time
import logging

class Utils:
    def __init__(self, driver):
        self.driver = driver
        # Inicializamos WebDriverWait UNA SOLA VEZ para todas las páginas
        self.wait = WebDriverWait(driver, 3)
    
    def do_click(self, locator):
        step_number = self.driver.step_counter
        logging.info(f"[PASO {step_number}] Intentamos hacer click en objeto {locator}")
        self.driver.step_counter += 1
        
        for intento in range(5):
            try:
                elemento = self.wait.until(EC.visibility_of_element_located(locator))
                elemento.click()
                
                logging.info(f"  -> [ÉXITO] Clic realizado.")
                break
                
            except (TimeoutException, ElementClickInterceptedException) as e:
                logging.warning(f"  -> [FALLO] Intento {intento + 1} de 5 fallido.")
                
                if intento == 4:
                    logging.error(f"  -> [ERROR CRÍTICO] No se pudo hacer clic en: {locator}")
                    raise Exception(f"Fallo definitivo en el paso: {step_number}")
                
    def do_double_click(self, locator):
        step_number = self.driver.step_counter
        logging.info(f"[PASO {step_number}] Intentamos hacer doble click en objeto {locator}")
        self.driver.step_counter += 1

        for intento in range(5):
            try:
                elemento = self.wait.until(EC.visibility_of_element_located(locator))
                actions = ActionChains(self.driver)
                actions.double_click(elemento).perform()
                
                logging.info(f"  -> [ÉXITO] Doble Clic realizado.")
                break
                
            except (TimeoutException, ElementClickInterceptedException) as e:
                logging.warning(f"  -> [FALLO] Intento {intento + 1} de 5 fallido.")
                
                if intento == 4:
                    logging.error(f"  -> [ERROR CRÍTICO] No se pudo hacer doble clic en: {locator}")
                    raise Exception(f"Fallo definitivo en el paso: {step_number}")
                    
    def do_right_click(self, locator):
        step_number = self.driver.step_counter
        logging.info(f"[PASO {step_number}] Intentamos hacer doble click en objeto {locator}")
        self.driver.step_counter += 1
        
        for intento in range(5):
            try:
                elemento = self.wait.until(EC.visibility_of_element_located(locator))
                actions = ActionChains(self.driver)
                actions.context_click(elemento).perform()
                
                logging.info(f"  -> [ÉXITO] Doble Clic realizado.")
                break
                
            except (TimeoutException, ElementClickInterceptedException) as e:
                logging.warning(f"  -> [FALLO] Intento {intento + 1} de 5 fallido.")
                
                if intento == 4:
                    logging.error(f"  -> [ERROR CRÍTICO] No se pudo hacer doble clic en: {locator}")
                    raise Exception(f"Fallo definitivo en el paso: {step_number}")
                    
    def do_hover(self, locator):
        step_number = self.driver.step_counter
        logging.info(f"[PASO {step_number}] Intentamos hacer hover en objeto {locator}")
        self.driver.step_counter += 1

        for intento in range(5):
            try:
                element = self.wait.until(EC.visibility_of_element_located(locator))
                actions = ActionChains(self.driver)
                actions.move_to_element(element).perform()
                
                logging.info(f"  -> [ÉXITO] Doble Clic realizado.")
                break
                
            except (TimeoutException, ElementClickInterceptedException) as e:
                logging.warning(f"  -> [FALLO] Intento {intento + 1} de 5 fallido.")
                
                if intento == 4:
                    logging.error(f"  -> [ERROR CRÍTICO] No se pudo hacer hover en: {locator}")
                    raise Exception(f"Fallo definitivo en el paso: {step_number}")
                    
    def do_drag_and_drop(self, source_locator, target_locator):
        step_number = self.driver.step_counter
        logging.info(f"[PASO {step_number}] Intentamos arrastrar objeto {source_locator} a objeto {target_locator}")
        self.driver.step_counter += 1

        for intento in range(5):
            try:
                sourceElement = self.wait.until(EC.visibility_of_element_located(source_locator))
                targetElement = self.wait.until(EC.visibility_of_element_located(target_locator))
                actions = ActionChains(self.driver)
                actions.drag_and_drop(sourceElement, targetElement).perform()
                
                logging.info(f"  -> [ÉXITO] Arrastre realizado.")
                break
                
            except (TimeoutException, ElementClickInterceptedException) as e:
                logging.warning(f"  -> [FALLO] Intento {intento + 1} de 5 fallido.")
                
                if intento == 4:
                    logging.error(f"  -> [ERROR CRÍTICO] No se pudo arrastrar objeto {source_locator} a objeto {target_locator}")
                    raise Exception(f"Fallo definitivo en el paso: {step_number}")
                
    def do_drag_by_offset(self, locator, xOffset, yOffset):
        step_number = self.driver.step_counter
        logging.info(f"[PASO {step_number}] Intentamos arrastrar objeto {locator} a ({xOffset}, {yOffset})")
        self.driver.step_counter += 1

        for intento in range(5):
            try:
                element = self.wait.until(EC.visibility_of_element_located(locator))
                actions = ActionChains(self.driver)
                actions.drag_and_drop_by_offset(element, xOffset, yOffset).perform()
                
                logging.info(f"  -> [ÉXITO] Arrastre realizado.")
                break
                
            except (TimeoutException, ElementClickInterceptedException) as e:
                logging.warning(f"  -> [FALLO] Intento {intento + 1} de 5 fallido.")
                
                if intento == 4:
                    logging.error(f"  -> [ERROR CRÍTICO] No se pudo arrastrar objeto {locator} a ({xOffset}, {yOffset})")
                    raise Exception(f"Fallo definitivo en el paso: {step_number}")
                    
    def do_send_keys(self, locator, text):
        step_number = self.driver.step_counter
        logging.info(f"[PASO {step_number}] Escribiendo '{text}' en objeto {locator}")
        self.driver.step_counter += 1

        for intento in range(5):
            try:
                elemento = self.wait.until(EC.visibility_of_element_located(locator))
                elemento.send_keys(text)
                
                logging.info(f"  -> [ÉXITO] Escritura realizada.")
                break
                
            except (TimeoutException, ElementNotInteractableException) as e:
                logging.warning(f"  -> [FALLO] Intento {intento + 1} de 5 fallido.")
                
                if intento == 4:
                    logging.error(f"  -> [ERROR CRÍTICO] No se pudo escribir en: {locator}")
                    raise Exception(f"Fallo definitivo en el paso: {step_number}")
                    
    def do_clear(self, locator):
        step_number = self.driver.step_counter
        logging.info(f"[PASO {step_number}] Eliminando el texto en objeto {locator}")
        self.driver.step_counter += 1

        for intento in range(5):
            try:
                elemento = self.wait.until(EC.visibility_of_element_located(locator))
                elemento.clear()
                
                logging.info(f"  -> [ÉXITO] Limpieza realizada.")
                break
                
            except (TimeoutException, ElementNotInteractableException) as e:
                logging.warning(f"  -> [FALLO] Intento {intento + 1} de 5 fallido.")
                
                if intento == 4:
                    logging.error(f"  -> [ERROR CRÍTICO] No se pudo limpiar el texto en: {locator}")
                    raise Exception(f"Fallo definitivo en el paso: {step_number}")
                    
    def get_text(self, locator):
        step_number = self.driver.step_counter
        logging.info(f"[PASO {step_number}]  Extrayendo texto de {locator}")
        self.driver.step_counter += 1

        for intento in range(5):
            try:
                elemento = self.wait.until(EC.visibility_of_element_located(locator))
                texto_elemento = elemento.text
                
                logging.info(f"  -> [ÉXITO] Texto extraido: {texto_elemento}.")
                return texto_elemento
                
            except (TimeoutException) as e:
                logging.warning(f"  -> [FALLO] Intento {intento + 1} de 5 fallido.")
                
                if intento == 4:
                    logging.error(f"  -> [ERROR CRÍTICO] No se pudo extraer el texto en: {locator}")
                    raise Exception(f"Fallo definitivo en el paso: {step_number}")
                
    def is_visible(self, locator):
        step_number = self.driver.step_counter
        logging.info(f"[PASO {step_number}]  Verificando visibilidad de {locator}")
        self.driver.step_counter += 1

        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            
            logging.info(f"  -> [INFO] El elemento SÍ es visible.")
            return True
        
        except TimeoutException:
            logging.info(f"  -> [INFO] El elemento NO es visible.")
            return False

    def force_wait(self, duration):
        time.sleep(duration)
        logging.info("[WAIT] " + duration + " segs.");