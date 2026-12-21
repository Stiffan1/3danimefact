"""King Paushya (PDF p.150). Fixed: ~40 yrs, crown, short black beard, deep blue silk."""
from characters._human import make, drawer
LOOK = make('#c98a5c', '#1f3f7a', '#e0b23a', '#1c130d', hair='crown', beard='short', crown=('#e0b23a', '#2fa84f'), mala='#e0b23a')
draw = drawer(LOOK, 0.3)
