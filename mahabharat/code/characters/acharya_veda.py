"""Acharya Veda, Uttanka's guru (PDF p.148). Fixed: ~60 yrs, grey jata bun, grey beard, white cloth."""
from characters._human import make, drawer
LOOK = make('#ad7348', '#f2ece0', '#ddd2bc', '#9a948a', hair='bun', beard='medium', tilak='#f4ecd8', mala='#6b3b1f')
draw = drawer(LOOK, 1.9)
