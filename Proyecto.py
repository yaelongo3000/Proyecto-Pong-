#Proyecto

import turtle
# se importa la biblioteca turtle  utilizada para crear la ventana gráfica, dibujar las paletas, las pelotas y actualizar el marcador en pantalla.
import os 
#Utilizado para ejecutar comandos del sistema operativo y reproducir el efecto de sonido (bounce.wav) en cada rebote.

wn = turtle.Screen()
# wn es el acronimo de "window", ventana en inglés, lo cual es la ventana para ejecutar el juego
wn.title("Proyecto de yael Iñiguez")
wn.bgcolor("black")
wn.setup(width=800, height=600)
wn.tracer(0)

# Puntuación utilizo las palabras en inglés para mas comodida a la hora de usar las demas funciones y herramientas
# Se inicializan las variables de puntuación para los dos jugadores
score_a = 0
score_b = 0

# Paddle A (panel del jugador A)
paddle_a = turtle.Turtle() #En Python, turtle.Turtle hace referencia a la clase Turtle dentro del módulo turtle integrado, que representa un lápiz de dibujo (o cursor) en pantalla que se mueve y dibuja sobre un lienzo.
paddle_a.speed(0) # es la velocidad de animación, no es la velocidad de movimiento
paddle_a.shape("square")
paddle_a.color("white")
paddle_a.shapesize(stretch_wid=5, stretch_len=1)
paddle_a.penup() #En el módulo turtle de Python, penup() levanta el lápiz virtual para que el cursor se mueva por la pantalla sin dibujar líneas.
paddle_a.goto(-350, 0)

# Paddle B
paddle_b = turtle.Turtle()
paddle_b.speed(0)
paddle_b.shape("square")
paddle_b.color("white")
paddle_b.shapesize(stretch_wid=5, stretch_len=1)
paddle_b.penup()
paddle_b.goto(350, 0)

# pelota
ball1 = turtle.Turtle()
ball1.speed(0)
ball1.shape("square")
ball1.color("green")
ball1.penup()
ball1.goto(0, 0)
ball1.dx = 2   # Velocidad horizontal: 2 píxeles por fotograma hacia la derecha
ball1.dy = -2  # Velocidad vertical: 2 píxeles por fotograma hacia abajo

# pelota 2
ball2 = turtle.Turtle()
ball2.speed(0)
ball2.shape("square")
ball2.color("blue")
ball2.penup()
ball2.goto(0, 0)
ball2.dx = -2
ball2.dy = -2

# pelota 3
ball3 = turtle.Turtle()
ball3.speed(0)
ball3.shape("square")
ball3.color("yellow")
ball3.penup()
ball3.goto(0, 0)
ball3.dx = 1
ball3.dy = 1

# Pelota 4
ball4 = turtle.Turtle()
ball4.speed(0)
ball4.shape("square")
ball4.color("red")
ball4.penup()
ball4.goto(0, 0)
ball4.dx = -1
ball4.dy = 1

balls = [ball1, ball2, ball3, ball4]

# 
pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Player A: 0  Player B: 0", align="center", font=("Courier", 24, "normal"))

# Function
#def usado para definir nuestra funcion paddle 
def paddle_a_up():   
	y = paddle_a.ycor() #En el módulo turtle de Python, .ycor() devuelve la coordenada Y actual (la posición vertical) de la tortuga en el plano cartesiano.
	y += 20
	paddle_a.sety(y)

def paddle_a_down():
	y = paddle_a.ycor()
	y -= 20
	paddle_a.sety(y)

def paddle_b_up():
	y = paddle_b.ycor()
	y += 20
	paddle_b.sety(y)

def paddle_b_down():
	y = paddle_b.ycor()
	y -= 20
	paddle_b.sety(y)

# Controles (Keyboard binding)
wn.listen()
wn.onkeypress(paddle_a_up, "w")
wn.onkeypress(paddle_a_down, "s")
wn.onkeypress(paddle_b_up, "Up")
wn.onkeypress(paddle_b_down, "Down")

# Main game loop
while True:
    wn.update()	

    for ball in balls:
        # Movimiento de la pelota
        # 1. ACTUALIZACIÓN DE POSICIÓN (Movimiento continuo)
        # Toma la coordenada actual (xcor/ycor) y le suma el desplazamiento (dx/dy).
        # Esto hace que la pelota avance unos píxeles en cada vuelta del bucle del juego.
        ball.setx(ball.xcor() + ball.dx)
        ball.sety(ball.ycor() + ball.dy)

        # chequeo de los bordes 
        # 2. REBOTES EN TECHO Y SUELO (Eje Y)
        # Si la pelota supera el límite superior (290 px, considerando el tamaño de la pelota):
        if ball.ycor() > 290: 
            ball.sety(290)
            ball.dy *= -1 # Invierte la dirección vertical (de subir pasa a bajar)
            os.system("afplay bounce.wav&") # Reproduce el sonido de rebote en segundo plano (&) en macOS

# Si la pelota baja más allá del límite inferior (-290 px):
        if ball.ycor() < -290:
            ball.sety(-290)
            ball.dy *= -1
            os.system("afplay bounce.wav&")
# 3. ANOTACIÓN DE PUNTOS EN BORDES LATERALES (Eje X)
        # Si la pelota cruza el límite derecho (390 px), significa que el Jugador B no la detuvo:
        if ball.xcor() > 390:
            ball.goto(0, 0) # Reinicia la pelota al centro de la cancha
            ball.dx *= -1 # Cambia el saque hacia el otro lado
            score_a += 1 # Suma 1 punto al Jugador A
            pen.clear() # Borra el marcador anterior para que no se encime el texto
            pen.write("Player A: {}  Player B: {}".format(score_a, score_b), align="center", font=("Courier", 24, "normal"))
    # Si la pelota cruza el límite izquierdo (-390 px), el Jugador A falló:
        if ball.xcor() < -390:
            ball.goto(0, 0)
            ball.dx *= -1
            score_b += 1    # Suma 1 punto al Jugador B
            pen.clear()
            pen.write("Player A: {}  Player B: {}".format(score_a, score_b), align="center", font=("Courier", 24, "normal"))
        # 1. COLISIÓN CON LAS PALETAS (Dentro del bucle for ball in balls)
        # Paleta derecha (paddle_b, ubicada en x = 350):
        # Verifica dos condiciones al mismo tiempo:
        #   a) Que la pelota esté en la zona frontal de la paleta (entre x = 340 y x = 350).
        #   b) Que la altura (Y) de la pelota coincida con el largo de la paleta (+40 px hacia arriba y -40 px hacia abajo desde su centro).
        if (ball.xcor() > 340 and ball.xcor() < 350) and (ball.ycor() < paddle_b.ycor() + 40 and ball.ycor() > paddle_b.ycor() -40):
            ball.setx(340)
            ball.dx *= -1
            os.system("afplay bounce.wav&")
# Paleta izquierda (paddle_a, ubicada en x = -350):
        # Misma lógica, pero revisando el lado izquierdo (entre x = -340 y x = -350).
        if (ball.xcor() < -340 and ball.xcor() > -350) and (ball.ycor() < paddle_a.ycor() + 40 and ball.ycor() > paddle_a.ycor() -40):
            ball.setx(-340) # Regresa la pelota al borde frontal para evitar que "atravese" o quede atrapada dentro de la paleta
            ball.dx *= -1   # Invierte la dirección horizontal (rebota hacia la izquierda)
            os.system("afplay bounce.wav&")

    #INTELIGENCIA ARTIFICIAL DE LA PALETA B 
    # Paso A: Elegir qué pelota perseguir (útil cuando hay varias pelotas en pantalla).
    # Asume inicialmente que la primera pelota es la más cercana y compara su posición X con las demás;
    # la que tenga mayor coordenada X es la que está más cerca de anotar en el lado derecho.
    closest_ball = balls[0]
    for ball in balls:
        if ball.xcor() > closest_ball.xcor():
            closest_ball = ball
# Paso B: Mover la paleta hacia la altura (Y) de la pelota elegida.
    # El margen "> 10" funciona como una "zona muerta" para que la paleta no tiemble ni vibre
    # al intentar alinearse píxel por píxel con el centro de la pelota.
    if paddle_b.ycor() < closest_ball.ycor() and abs(paddle_b.ycor() - closest_ball.ycor()) > 10:
        paddle_b_up() # Si la pelota está más arriba, sube la paleta

    elif paddle_b.ycor() > closest_ball.ycor() and abs(paddle_b.ycor() - closest_ball.ycor()) > 10:
       paddle_b_down() # Si la pelota está más abajo, baja la paleta
