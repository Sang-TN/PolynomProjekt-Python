# PolynomProjekt-Python

Man gibt ein Polynom als Text ein, z. B. `3x^2 - 2x + 1`. Das Programm zeichnet dann den Graphen, die Ableitung und die Nullstellen.
Die Grafik läuft mit **raylib** (Python-Paket `raylib`, importiert als `pyray`).

---

## Setup

CMake braucht ihr nicht. Python kompiliert nichts, und raylib wird über pip installiert.

```bash
python3 -m venv .venv            # einmal pro Rechner
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Die raylib-Funktionen heißen wie in C, nur klein mit Unterstrich:
`InitWindow` → `rl.init_window`, `DrawLine` → `rl.draw_line`, `GetCharPressed` → `rl.get_char_pressed` usw.

```python
import pyray as rl
```

---

## Klassendiagramm

```mermaid
classDiagram
    class Eingabe
    class Polynom {
        ableitung()
        nullstellen()
    }
    class Fenster
    Eingabe ..> Polynom : erzeugt
    Fenster --> Polynom : stellt dar
```

## Datenfluss

```mermaid
flowchart LR
    T(["Text<br/><code>3x^2 - 2x + 1</code>"])
    E["<b>Eingabe</b><br/>Text lesen<br/>parsen"]
    P["<b>Polynom</b><br/><code>[1, -2, 3]</code><br/>wert(x)<br/>ableitung()<br/>nullstellen()"]
    F["<b>Fenster</b><br/>Graph zeichnen<br/>Ableitung zeichnen<br/>Nullstellen markieren"]

    T --> E
    E -- "erzeugt" --> P
    P -- "wird übergeben" --> F

    classDef eingabe fill:#dbeafe,stroke:#2563eb,color:#000
    classDef polynom fill:#dcfce7,stroke:#16a34a,color:#000
    classDef fenster fill:#fef3c7,stroke:#d97706,color:#000
    class E eingabe
    class P polynom
    class F fenster
```

- **Eingabe** (`eingabe.py`) kennt nur Text. Am Ende gibt sie `Polynom(koeffizienten)` zurück. Ist der Text ungültig, wirft sie einen `ValueError`.
- **Polynom** (`polynom.py`) kennt nur Zahlen und importiert **kein raylib**. Deshalb kann man es testen, ohne ein Fenster zu öffnen.
- **Fenster** (`fenster.py`) bekommt ein fertiges Polynom und **fragt es nur ab**. Ableitung und Nullstellen berechnet es einmal im Konstruktor und nicht in jedem Frame.
  Die Ableitung ist selbst wieder ein `Polynom` und wird genauso gezeichnet, nur in einer anderen Farbe.
- **main.py** öffnet das Fenster (`rl.init_window`), ruft erst `Eingabe().starten()` und dann `Fenster(p).starten()` auf und schließt das Fenster am Ende wieder (`rl.close_window`).

### Wichtig: Koeffizienten immer aufsteigend

```
3x² - 2x + 1   →   Polynom([1, -2, 3])
                            a0  a1  a2
```

Die Reihenfolge wird nirgends umgedreht, in keiner Datei.

---

## Aufgabenverteilung

| Gruppe | Datei | Branch |
|---|---|---|
| Polynom | `polynom.py` | `feature/polynom` |
| Eingabe | `eingabe.py` | `feature/eingabe` |
| Fenster | `fenster.py` | `feature/fenster` |

**Regeln**
1. Jede Gruppe ändert **nur ihre eigene Datei**. Dann gibt es so gut wie keine Merge-Konflikte.
2. Methodennamen und Parameter bleiben so wie im Klassendiagramm. Wer etwas ändern will, sagt den anderen vorher Bescheid.
3. Bis `Polynom` fertig ist, testen die anderen Gruppen mit einem festen Beispiel, z. B. `Polynom([1, 0, 3])`.
4. Niemand pusht direkt auf `main`. Alles kommt über einen Pull Request rein.

---

## Git-Workflow

```mermaid
gitGraph
    commit id: "Gerüst"
    branch feature/polynom
    branch feature/eingabe
    branch feature/fenster
    checkout feature/polynom
    commit id: "wert()"
    commit id: "ableitung()"
    checkout main
    merge feature/polynom id: "PR Polynom"
    checkout feature/eingabe
    commit id: "parse()"
    merge main id: "git pull origin main"
    commit id: "starten()"
    checkout main
    merge feature/eingabe id: "PR Eingabe"
    checkout feature/fenster
    commit id: "Graph"
    merge main id: "main holen"
    commit id: "Nullstellen"
    checkout main
    merge feature/fenster id: "PR Fenster"
```

Jede Gruppe arbeitet auf ihrem eigenen Branch. Nach jedem gemergten PR holen sich die anderen den neuen Stand von `main` in ihren Branch.

### Einmalig: eigenen Branch anlegen

```bash
git switch main
git pull
git switch -c feature/polynom      # euren Branch-Namen einsetzen
git push -u origin feature/polynom
```

### Normal arbeiten

```bash
git add .
git commit -m "Horner-Verfahren fertig"
git push
```

### Wenn sich `main` geändert hat (vor jedem Pull Request)

```bash
# 1. Auf dem eigenen Branch alles committen
git add .
git commit -m "..."

# 2. Neuesten Stand von main in den eigenen Branch holen
git pull origin main

# 3. Falls es Konflikte gibt: Dateien reparieren, dann
git add .
git commit

# 4. Testen, ob noch alles läuft
python main.py

# 5. Eigenen Branch hochladen
git push
```

<details>
<summary>Alternative: mit Wechsel auf main (macht dasselbe)</summary>

```bash
git commit ...                 # eigene Arbeit sichern
git switch main
git pull                       # main aktualisieren
git switch feature/polynom
git merge main                 # main in den eigenen Branch holen
git push
```
</details>

### Pull Request

1. Auf GitHub einen **Pull Request** von eurem Branch nach `main` öffnen.
2. Jemand aus einer **anderen Gruppe** schaut ihn an und merged ihn.
3. Danach holen sich alle anderen Gruppen den neuen Stand (siehe oben).
