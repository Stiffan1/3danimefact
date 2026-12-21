"""Lokapitamaha Brahma (appears to Vyasa, PDF p.36-38). Fixed: golden skin, long white beard,
gold crown, red silk, shown in a divine glow."""
from characters._human import make, drawer
LOOK = make('#e0a860', '#b8323a', '#f0c040', '#f1eee8', hair='crown', beard='xlong',
            crown=('#f0c040', '#3a7bd5'), tilak='#c0262c', mala='#f0c040')
draw = drawer(LOOK, 2.1)
