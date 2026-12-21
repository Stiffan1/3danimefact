"""Takshaka in disguise as a wandering kshapanaka (PDF p.152). Fixed: ash-grey skin, matted grey hair, dark loincloth."""
from characters._human import make, drawer
LOOK = make('#8c8478', '#4a3d33', '#4a3d33', '#5e5850', hair='jata', beard='medium', iris='#2f8a3a', thread=False)
draw = drawer(LOOK, 0.2)
