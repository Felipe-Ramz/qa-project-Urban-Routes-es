# Proyecto Sprint 9: Urban Routes - Automatización de pruebas

---
En este proyecto se están realizando el proceso de automatización de pruebas para el servicio Urban Routes por medio de su servidor, desde su principio (poner las direcciones, seleccionar el método de transporte, agregar su número telefónico junto con su verificación, agregar su método de pago, mensajes adicionales, y productos adicionales) hasta su fin que es confirmar todos estos aspectos para pedir el vehículo.

---
## Requisitos
Para utilizar correctamente este proyecto se es necesario descargar:
- Libreria Selenium.

Es posible descargarlas mediante este comando: ```pip install selenium```.

Estas son fundamentales para las pruebas:
- WebDriver permite controlar el navegador para interactuar con el servido
- By busca y filtra los datos necesarios para interactuar con el código.
- WebDriverWait regala una espera necesaria al servidor para que el código funcione sin error.
---
## Guia
El proyecto sigue el patrón Page Object Model (POM):
- UrbanRoutesPage es la clase que guarda los localizadores (By etc.) y los métodos para interactuar con ellos (como confirm_taxi, etc.).
- TestUrbanRoutes contiene 'test_set_route' y 'test_taxi_walkthrough' la primera sirve para confirmar que los pasos están funcionando correctamente, la segunda es la que hace todo el proceso general.

Las pruebas se construyen con el framework unittest de Python.

---
Para correr las pruebas se puede hacer mediante el comando: ```"python main.py"``` desde la terminal o directamente en 'Current file'.

La documentación de html se consultó directamente desde el servidor de Urban Routes.