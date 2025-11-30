Actividad OpenCV – Color Space Conversions

Este proyecto corresponde a la actividad de OpenCV del Taller de Inteligencia Artificial (4to año). El objetivo es aplicar conversiones de espacio de color usando la librería OpenCV y una imagen local llamada michi.jpg.

El programa carga la imagen y la convierte a tres formatos diferentes: escala de grises (GRAY), HSV y LAB (CIE L*a*b*). Cada versión procesada se muestra en pantalla y también se guarda automáticamente en una carpeta llamada outputs.

Instalación:
Para instalar las dependencias necesarias, ejecutar en la terminal:
pip install -r requirements.txt

Ejecución del programa:
Para ejecutar el proyecto, usar el siguiente comando:
python main.py michi.jpg
Las imágenes generadas aparecerán dentro de la carpeta outputs.

Estructura del proyecto:
El proyecto contiene los siguientes archivos principales:

main.py

michi.jpg

requirements.txt

README.md
La carpeta outputs se crea automáticamente cuando el programa genera las imágenes convertidas.

Información del proyecto:
Este proyecto utiliza OpenCV (opencv-python).
Realiza tres conversiones de color: GRAY, HSV y LAB.
Usa la imagen michi.jpg ubicada en la misma carpeta que el código.

Autor:
Silvina Fretes
4to año "A" Robótica
Taller de IA – Actividad OpenCV
