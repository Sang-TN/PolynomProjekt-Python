import pyray as rl


class Fenster:
    """Zeichnet ein Polynom, seine Ableitung und seine Nullstellen."""

    PIXEL_PRO_EINHEIT = 40  # Zoom: so viele Pixel sind eine Einheit

    def __init__(self, polynom):
        self.polynom = polynom
        # Laut README: nur EINMAL berechnen, nicht in jedem Frame
        self.ableitung = polynom.ableitung()
        self.nullstellen = polynom.nullstellen()

    def starten(self):
        # Das Fenster wurde schon in main.py geöffnet (rl.init_window)
        while not rl.window_should_close():
            rl.begin_drawing()
            rl.clear_background(rl.RAYWHITE)

            self._achsen_zeichnen()
            self._graph_zeichnen(self.polynom, rl.BLUE)
            self._graph_zeichnen(self.ableitung, rl.ORANGE)
            self._nullstellen_zeichnen()

            rl.draw_text("f(x)", 10, 10, 20, rl.BLUE)
            rl.draw_text("f'(x)", 10, 35, 20, rl.ORANGE)
            rl.end_drawing()

    def _zu_bildschirm(self, x, y):
        """Rechnet Mathe-Koordinaten in Pixel um (Ursprung in der Mitte)."""
        px = rl.get_screen_width() / 2 + x * self.PIXEL_PRO_EINHEIT
        py = rl.get_screen_height() / 2 - y * self.PIXEL_PRO_EINHEIT  # y zeigt nach oben
        py = max(-10000, min(10000, py))  # riesige Werte abschneiden
        return int(px), int(py)

    def _achsen_zeichnen(self):
        breite = rl.get_screen_width()
        hoehe = rl.get_screen_height()
        mx, my = self._zu_bildschirm(0, 0)
        rl.draw_line(0, my, breite, my, rl.DARKGRAY)  # x-Achse
        rl.draw_line(mx, 0, mx, hoehe, rl.DARKGRAY)   # y-Achse

    def _graph_zeichnen(self, polynom, farbe):
        breite = rl.get_screen_width()
        vorher = None
        for px in range(breite + 1):
            x = (px - breite / 2) / self.PIXEL_PRO_EINHEIT
            punkt = self._zu_bildschirm(x, polynom.wert(x))
            if vorher is not None:
                rl.draw_line(vorher[0], vorher[1], punkt[0], punkt[1], farbe)
            vorher = punkt

    def _nullstellen_zeichnen(self):
        for x in self.nullstellen:
            sx, sy = self._zu_bildschirm(x, 0)
            rl.draw_circle(sx, sy, 6, rl.RED)
            rl.draw_text(f"{x:.2f}", sx + 8, sy + 8, 18, rl.RED)


# Nur zum Testen, solange polynom.py noch leer ist (Regel 3 im README).
# Wird nicht ausgeführt, wenn main.py diese Datei importiert.
if __name__ == "__main__":

    class TestPolynom:
        """Platzhalter für x² - 4, also Polynom([-4, 0, 1])."""

        def __init__(self, koeffizienten):
            self.koeffizienten = koeffizienten

        def wert(self, x):
            return sum(a * x**i for i, a in enumerate(self.koeffizienten))

        def ableitung(self):
            return TestPolynom([i * a for i, a in enumerate(self.koeffizienten)][1:])

        def nullstellen(self):
            return [-2.0, 2.0]  # fest eingetragen, nur für den Test

    rl.init_window(800, 600, "Fenster-Test")
    rl.set_target_fps(60)
    Fenster(TestPolynom([-4, 0, 1])).starten()
    rl.close_window()
