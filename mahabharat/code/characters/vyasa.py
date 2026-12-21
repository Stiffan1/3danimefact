"""Maharshi Vedavyasa (Krishna Dvaipayana). Book: very dark skin, tawny matted locks,
blazing eyes, brownish beard and moustache (PDF p.784). Composer of the epic (p.38)."""
from characters._human import make, drawer
LOOK = make('#4a3020', '#a8875a', '#8a6a40', '#a8743a', hair='jata', beard='long', beard_col='#8a6038',
            iris='#c8861e', eye_h=13, tilak='#e8d4a0', mala='#6b3b1f', staff=True)
draw = drawer(LOOK, 0.9)
