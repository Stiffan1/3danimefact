"""Somashrava, son of rishi Shrutashrava, Janamejaya's purohit (PDF p.136). Fixed: young ascetic."""
from characters._human import make, drawer
LOOK = make('#b8794a', '#e8c070', '#d9a441', '#2a1c12', hair='bun', beard='short', beard_col='#2a1c12',
            tilak='#f4ecd8', mala='#6b3b1f')
draw = drawer(LOOK, 1.3)
