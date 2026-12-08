import pyray as rl
import random

Zeichen = ""

Hochzahl = False
Vorfaktor1 = "+"
Vector = []
Zahl = ""
Exponent = ""

class EingabeFenster:
    screen_width = 800
    screen_height = 600
 
    rl.init_window(screen_width, screen_height, b"Eingabe Funktion")
    rl.set_target_fps(60)
 
    textfeldaktiv = False
 
    def Fenster():
        textfeldaktiv = False
        while not rl.window_should_close():    
            maus = rl.get_mouse_position()
 
            if rl.is_mouse_button_pressed(rl.MOUSE_BUTTON_LEFT):
                textfeldaktiv = (100 <= maus.x <= 600 and 180 <= maus.y <= 230)
 
            if textfeldaktiv:
                zeichen = rl.get_char_pressed()
 
                while zeichen > 0:
                    eingabe += zeichen
                    zeichen = rl.get_char_pressed()
    Fenster()
 
class EingabeVector(EingabeFenster):
    def __init__(self, eingabe=""):
        self.eingabe = eingabe 
            

class PolynomEingabe:

    def __init__(self, Zeichen):
       self.Zeichen = Zeichen
    def lesePolynom(self):
        for i in range(len(Zeichen)):

            if Zeichen[i] == '-':
                Vorfaktor1 = "-"
                Hochzahl = False
                Exponent = ""

            elif Zeichen[i] == '+':
                Vorfaktor1 = "+"
                Hochzahl = False
                Exponent = ""

            elif Zeichen[i] == '^':
                Hochzahl = True

            elif Zeichen[i].isdigit():
                if Hochzahl:
                    Exponent += Zeichen[i]
                else:
                    Zahl += Zeichen[i]

            elif Zeichen[i] .isalpha():
                Hochzahl = False
                if Zahl == "":
                    Zahl = "1"

                if Vorfaktor1 == "-":
                    Vector.append(-int(Zahl))
                else:
                    Vector.append(int(Zahl))

                Zahl = ""

            if i == len(Zeichen) - 1 and Zahl != "":
                if Vorfaktor1 == "-":
                    Vector.append(-int(Zahl))
                else:
                    Vector.append(int(Zahl))
                Zahl = ""
        return self.Vector

