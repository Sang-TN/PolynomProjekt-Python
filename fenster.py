import pyray as rl


class Fenster:

    PIXEL_PRO_EINHEIT = 40 

    def __init__(self, polynom):
        self.polynom = polynom
        self.ableitung = polynom.ableitung()
        self.nullstellen = polynom.nullstellen()