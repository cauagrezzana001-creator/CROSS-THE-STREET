# 🐜 Atravessar a Rua (Street Crossing Remake)

An arcade street-crossing game inspired by *Frogger* and *Crossy Road*, built in **Python** using **Pygame Zero (`pgzero`)**.

## 🎮 About the Game
Guide your insect safely from the bottom to the top across busy multi-lane roads. Dodge incoming vehicles at varying speeds and survive all **5 levels** to win!

### ✨ Features
* **Playable Character Choice (Mouse Selection):**
  * **Ant (Formiga):** Fast movement speed, **1 Life**.
  * **Beetle (Besouro):** Tanky build with **2 Lives** to survive an extra hit.
* **Animated Sprites:** Smooth multi-frame walking animations and directional rotation for the characters.
* **5 Progressive Levels:** Vehicle speed and traffic density scale up as you advance through each stage.
* **Instant Restart:** Press `R` at any time on the Game Over screen to jump right back to the character selection menu.

## 🕹️ Controls
* **Left Mouse Click:** Select your character on the main menu.
* **Arrow Keys (↑ ↓ ← →):** Move across the lanes to reach the top.
* **R Key:** Restart the game after a Game Over.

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
├── main.py      # game code
└── images/      # sprites used by the game (Pygame Zero loads them from here)
```
