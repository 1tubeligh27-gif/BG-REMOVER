BG REMOVER
A Simple GUI Background Removal Tool for Game Developers
I built this lightweight desktop tool to make game asset creation easier. When you're making coins, character sprites, or UI elements, you need clean, transparent cutouts — and doing that manually in an image editor is slow. This tool wraps the rembg library in a simple GUI so you can remove backgrounds in a few clicks.

Why I Built It
Game dev workflow: Fast cutouts for coins, characters, and props

No Photoshop required: One-click background removal


Setup
bash
git clone https://github.com/1tubeligh27-gif/BG-REMOVER
cd BG-REMOVER
pip install -r requirements.txt
Run
bash
python app.py
How It Works
Launch the app

Select an image

Click Remove Background

Save the transparent PNG

Requirements
Python 3.8+

rembg

Pillow

tkinter (usually bundled with Python)
