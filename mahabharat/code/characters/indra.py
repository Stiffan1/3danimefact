"""Devaraj Indra (rider of the bull, man with the horse; PDF p.149, 153). Fixed: fair, tall gold crown, blue silk, vajra."""
from characters._human import make, drawer
LOOK = make('#e3b184', '#2a4fa8', '#f0c040', '#1c130d', hair='crown', beard='moustache', crown=('#f0c040', '#c0262c'), mala='#f0c040')
draw = drawer(LOOK, 1.5)
