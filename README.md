# 🐜 Atravessar a Rua (Street Crossing Remake)

An arcade street-crossing game inspired by *Frogger* and *Crossy Road*, built in **Python** using **Pygame Zero (`pgzero`)**.

<p align="center">
  <img src="screenshots/jogando.gif" alt="Gameplay: the ant crossing the street" width="600">
</p>

## 🎮 About the Game
Guide your insect safely from the bottom to the top across busy multi-lane roads. Dodge incoming vehicles at varying speeds and survive all **5 levels** to win!

### ✨ Features
* **6 Languages:** The game starts by asking which language you speak — **Português**, **English**, **Español**, **Français**, **Italiano** or **Deutsch** — and shows every text in that language.
* **Sound & Music:** 8-bit background music while you play, plus sounds for crashes, level up, victory and game over. Press `M` to turn the sound on or off.
* **Time Scoreboard:** A timer on screen while you play, your final time when you win, and your best time since the game was opened.
* **Playable Character Choice (Mouse Selection):**
  * **Ant (Formiga):** Fast movement speed, **1 Life**.
  * **Beetle (Besouro):** Tanky build with **2 Lives** to survive an extra hit.
* **Animated Sprites:** Smooth multi-frame walking animations and directional rotation for the characters.
* **5 Progressive Levels:** Vehicle speed and traffic density scale up as you advance through each stage.
* **Instant Restart:** Press `R` at any time on the Game Over screen to jump right back to the character selection menu.

## 📸 Screenshots

| Language select | Português |
| :---: | :---: |
| <img src="screenshots/idioma.png" width="400"> | <img src="screenshots/menu.png" width="400"> |
| **English** | **Español** |
| <img src="screenshots/menu_en.png" width="400"> | <img src="screenshots/menu_es.png" width="400"> |
| **Français** | **Italiano** |
| <img src="screenshots/menu_fr.png" width="400"> | <img src="screenshots/menu_it.png" width="400"> |
| **Deutsch** | **Level 1 – *Rua tranquila*** |
| <img src="screenshots/menu_de.png" width="400"> | <img src="screenshots/fase1.png" width="400"> |
| **Level 3 – *Motos apressadas*** | **Level 4 – *Corredor de onibus*** |
| <img src="screenshots/fase3.png" width="400"> | <img src="screenshots/fase4.png" width="400"> |
| **Level 5 – *Avenida maluca*** | **Victory with your time** |
| <img src="screenshots/fase5.png" width="400"> | <img src="screenshots/vitoria.png" width="400"> |
| **Game Over** | **Best time on the menu** |
| <img src="screenshots/gameover.png" width="400"> | <img src="screenshots/menu_com_recorde.png" width="400"> |

## 🚦 Levels

| # | Name | What changes |
| :---: | --- | --- |
| 1 | Rua tranquila | Few cars, slow traffic, to learn the controls |
| 2 | Hora do rush | Three cars per lane at medium speed |
| 3 | Motos apressadas | Very fast motorcycle lanes mixed with slow lanes |
| 4 | Corredor de onibus | Long buses and trucks |
| 5 | Avenida maluca | Everything together, fast and crowded |

## 🕹️ Controls
* **Left Mouse Click:** Choose your language, then your character.
* **Arrow Keys (↑ ↓ ← →):** Move across the lanes to reach the top.
* **R Key:** Restart the game after a Game Over (your language is kept).
* **L Key:** On the character menu, go back and change the language.
* **M Key:** Turn sound and music on or off.

## 🚀 How to Run Locally
1. Make sure you have **Python 3** installed.
2. Install Pygame Zero:
   ```bash
   pip install pgzero
   ```
3. In the project folder, start the game:
   ```bash
   pgzrun main.py
   ```

## 📁 Project Structure
```
CROSS-THE-STREET/
├── main.py        # game code
├── images/        # sprites used by the game (Pygame Zero loads them from here)
├── sounds/        # sound effects (.wav) and background music (.ogg), made for this game
└── screenshots/   # pictures used in this README
```
