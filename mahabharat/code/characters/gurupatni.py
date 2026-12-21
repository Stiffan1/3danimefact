"""Wife of Acharya Veda (PDF p.149, 152). Fixed: ~45 yrs, maroon sari with gold border, black bun."""
from characters._human import make, drawer
LOOK = make('#b9794c', '#8a2430', '#e0b23a', '#1c130d', hair='f_bun', female=True, blouse='#e0b23a')
draw = drawer(LOOK, 1.1)
