"""Uttanka, disciple of Acharya Veda (Paushya Parva, PDF p.148-152). Fixed: ~20 yrs,
shaved head with shikha, no beard, saffron dhoti, rudraksha."""
from characters._human import make, drawer
LOOK = make('#c08454', '#e07b26', '#c96a1c', '#1c130d', hair='shikha', beard='none', tilak='#f4ecd8', mala='#6b3b1f')
draw = drawer(LOOK, 0.6)
