<h1 align="center">🐜 Atravessar a Rua — Cross the Street</h1>

<p align="center">
  <b>A pixel-art arcade game in Python where a tiny ant (or a tough beetle) has to survive eight busy roads.</b><br>
  Inspired by <i>Frogger</i> and <i>Crossy Road</i> · made with <a href="https://pygame-zero.readthedocs.io/">Pygame Zero</a>
</p>

<p align="center">
  <img alt="Python 3" src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white">
  <img alt="Pygame Zero" src="https://img.shields.io/badge/Pygame%20Zero-1.2-2E8B57">
  <img alt="6 languages" src="https://img.shields.io/badge/languages-6-orange">
  <img alt="Platforms" src="https://img.shields.io/badge/runs%20on-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey">
  <img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-blue">
</p>

<p align="center">
  <img src="screenshots/jogando.gif" alt="Gameplay: the ant crossing the street" width="600">
</p>

## ⚡ Play in 1 minute

You only need **Python 3** ([download](https://www.python.org/downloads/) — on Windows, tick **"Add python.exe to PATH"** in the installer).

```bash
git clone https://github.com/cauagrezzana001-creator/CROSS-THE-STREET.git
cd CROSS-THE-STREET
pip install -r requirements.txt
pgzrun main.py
```

No Git? Click the green **Code** button above → **Download ZIP**, unzip it, open a terminal in the folder and run the last two commands.

> If `pgzrun` is not found, use `python -m pgzero main.py` instead.

## ✨ Features

* 🐜 **Two characters:** the **Ant** is fast but has **1 life**; the **Beetle** is slower but has **2 lives**.
* 🚦 **8 levels** that get harder: faster cars, speeding motorbikes, long buses and trucks, a traffic jam, wrong-way lanes and a final avenue.
* 🌍 **6 languages:** the game starts by asking which language you speak — **Português**, **English**, **Español**, **Français**, **Italiano** or **Deutsch** — and every text follows your choice.
* 🎵 **8-bit music and sound effects** made for this game: crashes, level up, victory and game over. Press `M` to mute.
* ⏱️ **Time scoreboard:** a timer while you play, your final time when you win, and your best time of the session. Can you beat **0:30**?
* 🎮 **Arrow keys or W A S D**, with walking animation and rotation.
* 🖥️ Same game speed on any computer (30, 60 or 144 FPS).

## 🕹️ Controls

| Key | Action |
| :---: | --- |
| **Mouse click** | Choose your language, then your character |
| **← ↑ → ↓** or **W A S D** | Move |
| **R** | Restart after Game Over or victory (keeps your language) |
| **L** | On the character menu, change the language |
| **M** | Sound and music on/off |

## 🚦 Levels

| # | Name | What changes |
| :---: | --- | --- |
| 1 | Rua tranquila *(Quiet street)* | Few cars, slow traffic, to learn the controls |
| 2 | Hora do rush *(Rush hour)* | Three cars per lane at medium speed |
| 3 | Motos apressadas *(Speedy motorbikes)* | Very fast motorbike lanes mixed with slow lanes |
| 4 | Corredor de onibus *(Bus lane)* | Long buses and trucks |
| 5 | Avenida maluca *(Crazy avenue)* | Everything together, fast and crowded |
| 6 | Engarrafamento *(Traffic jam)* | Slow cars packed bumper to bumper — find the tiny gaps |
| 7 | Contramao *(Wrong way)* | Lanes switch direction with very different speeds |
| 8 | Avenida final *(Final avenue)* | The final challenge: fast traffic in every lane |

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
| **Level 5 – *Avenida maluca*** | **Level 6 – *Engarrafamento*** |
| <img src="screenshots/fase5.png" width="400"> | <img src="screenshots/fase6.png" width="400"> |
| **Level 7 – *Contramao*** | **Level 8 – *Avenida final*** |
| <img src="screenshots/fase7.png" width="400"> | <img src="screenshots/fase8.png" width="400"> |
| **Victory with your time** | **Game Over** |
| <img src="screenshots/vitoria.png" width="400"> | <img src="screenshots/gameover.png" width="400"> |
| **Best time on the menu** | |
| <img src="screenshots/menu_com_recorde.png" width="400"> | |

## 🤝 Contributing

Ideas and pull requests are welcome! Some easy ways to help:

* 🌍 **Add your language:** copy one block of the `TEXTOS` dictionary in `main.py`, translate it, and add a button to `botoes_idioma`.
* 🚗 **Create a new level:** each level in `fases` is just a list of lanes `(y, speed, vehicles)`.
* 🐞 **Found a bug?** Open an issue describing what happened.

## 📁 Project Structure

```
CROSS-THE-STREET/
├── main.py            # the whole game (commented in Portuguese)
├── requirements.txt   # pgzero
├── LICENSE            # MIT
├── images/            # sprites used by the game (Pygame Zero loads them from here)
├── sounds/            # sound effects (.wav) and background music (.ogg), made for this game
└── screenshots/       # pictures used in this README
```

## 📜 License

[MIT](LICENSE) — free to play, study, modify and share. The sprites were created with the help of AI; the music and sound effects were generated in code for this project.

---

### 🇧🇷 Em português

Jogo de arcade feito em Python com Pygame Zero: leve a formiga (rápida, 1 vida) ou o besouro (forte, 2 vidas) até o outro lado de ruas cada vez mais movimentadas, em 8 fases. O jogo tem 6 idiomas, música 8-bit, efeitos sonoros e placar de tempo. Para jogar: instale o Python 3, rode `pip install -r requirements.txt` e depois `pgzrun main.py` na pasta do projeto. Use as setas ou W A S D para andar.

<p align="center">⭐ If you had fun, leave a star — it helps other people find the game!</p>
