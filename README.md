# Proyecto Sprint 9: Urban Routes - Automatización de pruebas

---
En este proyecto se están realizando el proceso de automatización de pruebas para el servicio Urban Routes por medio de su servidor, desde su principio (poner las direcciones, seleccionar el método de transporte, agregar su número telefónico junto con su verificación, agregar su método de pago, mensajes adicionales, y productos adicionales) hasta su fin que es confirmar todos estos aspectos para pedir el vehículo.

---
## Requisitos
Para utilizar correctamente este proyecto es necesario descargar:
- Libreria Selenium.
- Pytest

Es posible descargarlas mediante este comando: ```pip install -r requirements.txt```.

Estas son fundamentales para las pruebas:
- WebDriver permite controlar el navegador para interactuar con el servido
- By busca y filtra los datos necesarios para interactuar con el código.
- WebDriverWait regala una espera necesaria al servidor para que el código funcione sin error.
---
## Guia
El proyecto sigue el patrón Page Object Model (POM):
- UrbanRoutesPage es la clase que guarda los localizadores (By etc.) y los métodos para interactuar con ellos (como add_card_number, etc.).
- TestUrbanRoutes contiene todos los test para verificar que todo esté funcionando correctamente.

Las pruebas se construyen con el framework pytest de Python.

---
Para correr las pruebas se puede hacer mediante el comando: ```pytest main.py -v``` desde la terminal o directamente en 'Current file'.

La documentación de html se consultó directamente desde el servidor de Urban Routes.