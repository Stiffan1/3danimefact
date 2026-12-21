"""Rishi Shrutashrava (PDF p.136). Fixed: old sage, white jata, long white beard, ochre."""
from characters._human import make, drawer
LOOK = make('#a46a40', '#c98a4a', '#b0703a', '#e8e4dc', hair='bun', beard='long', tilak='#f4ecd8', mala='#6b3b1f', eye_h=9)
draw = drawer(LOOK, 2.6)
