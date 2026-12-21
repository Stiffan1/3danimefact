"""Prince Bhimasena, brother of Janamejaya (Paushya Parva, PDF p.135). Fixed look."""
from characters._human import make, drawer
LOOK = make('#cf9466', '#8a3a8a', '#e0b23a', '#1c130d', hair='crown', beard='short', beard_col='#1c130d',
            crown=('#e0b23a', '#c0262c', True), mala='#e0b23a')
draw = drawer(LOOK, 9*0.3)
