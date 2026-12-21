"""Queen of King Paushya, owner of the divine kundals (PDF p.150-151). Fixed: red silk sari, small crown."""
from characters._human import make, drawer
LOOK = make('#d9a070', '#b01e2e', '#f0c040', '#1c130d', hair='f_crown', female=True, crown=('#f0c040', '#2fa84f', True), blouse='#f0c040')
draw = drawer(LOOK, 2.2)
