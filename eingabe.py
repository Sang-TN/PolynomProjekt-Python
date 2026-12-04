import pyray as rl
from pyray import *
import random
 
class EingabeFenster:
    screen_width = 800
    screen_height = 600
 
    init_window(screen_width, screen_height, b"Eingabe Funktion")
    set_target_fps(60)
 
    textfeldaktiv = False
 
    def Fenster():
        while not window_should_close():    
            maus = get_mouse_position()
 
            if is_mouse_button_pressed(MOUSE_BUTTON_LEFT):
                textfeldaktiv = (100 <= maus.x <= 600 and 180 <= maus.y <= 230)
 
            if textfeldaktiv:
                zeichen = get_char_pressed()
 
                while zeichen > 0:
                    eingabe += zeichen
                    zeichen = get_char_pressed()
    Fenster()
 
class EingabeVector(EingabeFenster):
    def __init__(self):
        self.eingabe
 
    for Zeichen in text_length(self.eingabe):
        if Zeichen