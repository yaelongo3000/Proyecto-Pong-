# Juego de Pingpong retro
##### Yael Uriel Iñiguez Domínguez - 2233522926
##### Proyecto final (Explicación)

------------

### NOTA: 

###### Para ejecutar este programa es necesario tener instalado **Python 3** junto con la biblioteca **turttle** y **os** (incluida por defecto en la mayoría de instalaciones de Python)

### Descripción:

Este proyecto es un juego de pingpong retro escrito en python donde puedes controlar un jugador, el juego consiste en evitar que las pelotas sobrepasen el lado de tu terreno de juego (Izquierdo) mientras una IA evitara lo mismo solo que de su lado (Derecho), el juego cuenta con un puntaje, si un pelota sobrepasa tu terreno se le agrega un punto al contrincante y viceversa.


 ### Funcionamiento del programa:

Este proyecto es una versión del clásico juego **Pong** desarrollada en Python utilizando la librería gráfica `turtle`. 

* **Dinámica del juego:** A diferencia del Pong tradicional, el juego cuenta con **4 pelotas simultáneas** (verde, azul, amarilla y roja) que rebotan en los bordes superior e inferior y en las paletas de los jugadores.
* **Controles:** 
  * **Jugador A (izquierda):** Se controla manualmente con las teclas `W` (arriba) y `S` (abajo).
  * **Jugador B (derecha):** Cuenta con una **IA automática** que detecta cuál de las 4 pelotas está más cerca de su lado y mueve la paleta para intentar bloquearla (también permite control manual con las flechas `↑` y `↓`).
* **Puntuación:** Cada vez que una pelota cruza el borde detrás de una paleta, se suma un punto al jugador contrario en el marcador superior y esa pelota vuelve al centro.


### Funciones principales:

* **`paddle_a_up()` / `paddle_a_down()`:** Controlan el movimiento vertical de la paleta del Jugador A sumando o restando 20 píxeles en el eje Y.
* **`paddle_b_up()` / `paddle_b_down()`:** Controlan el movimiento vertical de la paleta del Jugador B (usadas tanto por la IA como por el teclado).
* **Control de eventos (`wn.listen()` / `wn.onkeypress()`):** Detectan las pulsaciones de las teclas `W`, `S` y las flechas `↑`, `↓` para mover las paletas en tiempo real.
* **Bucle principal (`while True`):** Actualiza la pantalla continuamente (`wn.update()`) y gestiona cuatro tareas clave:
  * **Movimiento y rebote en bordes:** Desplaza las 4 pelotas según su velocidad (`dx`, `dy`) e invierte su dirección vertical al tocar los límites superior o inferior (`y = ±290`).
  * **Sistema de puntuación:** Detecta cuando una pelota cruza los bordes laterales (`x = ±390`), reinicia su posición al centro y actualiza el marcador en pantalla.
  * **Detección de colisiones:** Comprueba si alguna pelota choca contra las coordenadas de las paletas para rebotarla en dirección contraria y reproducir el sonido.
  * **Inteligencia Artificial (Jugador B):** Evalúa cuál de las 4 pelotas tiene la coordenada `X` más cercana al lado derecho y mueve automáticamente la paleta B hacia la altura (`Y`) de esa pelota.


### Herramientas y conceptos utilizados:

## Herramientas y conceptos utilizados

### Herramientas
* **Python 3:** Lenguaje de programación principal del proyecto.
* **Módulo `turtle`:** Librería estándar de Python utilizada para crear la ventana gráfica, dibujar las paletas, las pelotas y actualizar el marcador en pantalla.
* **Módulo `os`:** Utilizado para ejecutar comandos del sistema operativo y reproducir el efecto de sonido (`bounce.wav`) en cada rebote.

### Conceptos de programación
* **Bucle de juego (*Game Loop*):** Uso de un ciclo infinito (`while True`) con actualización manual de fotogramas (`wn.tracer(0)` y `wn.update()`) para lograr movimiento fluido.
* **Estructuras de datos (Listas):** Almacenamiento de las 4 pelotas en una lista (`balls`) para iterar sobre ellas con ciclos `for` en lugar de repetir código.
* **Programación orientada a eventos:** Vinculación de entradas del teclado (`onkeypress`) con funciones específicas para controlar el movimiento.
* **Lógica de colisiones y geometría:** Uso de coordenadas cartesianas (`X`, `Y`) y operadores condicionales (`if/elif`) para detectar rebotes contra los bordes y las paletas.
* **Algoritmo básico de IA:** Evaluación comparativa de distancias en el eje X para identificar la pelota más cercana y automatizar el seguimiento de la paleta B.

## Conclusión

## Conclusión y autoevaluación

El desarrollo de este proyecto me permitió aplicar de forma práctica conceptos fundamentales de programación como ciclos, listas, condicionales y manejo de eventos en un entorno gráfico. 

* **Logros:** El mayor acierto fue escalar el juego clásico de una sola pelota a **cuatro pelotas simultáneas** sin duplicar código innecesariamente, además de implementar una **inteligencia artificial básica** funcional que responde en tiempo real a la pelota más cercana.
* **Retos superados:** Ajustar las coordenadas exactas para las colisiones entre las pelotas y las paletas, así como controlar la velocidad de actualización de la pantalla (`wn.tracer(0)`) para evitar parpadeos.
* **Áreas de mejora:** A futuro, el proyecto podría mejorarse añadiendo límites para evitar que las paletas salgan de la ventana por arriba o por abajo, usando una librería de audio multiplataforma (como `pygame` o `winsound`) para que el sonido funcione en cualquier sistema operativo, y agregando un menú de inicio o límite de puntos para declarar un ganador.
