"""Shared Toon Puppet rig. Every character file passes a fixed LOOK dict,
so the same character always renders with the same face and costume."""
import math

def rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))

INK = rgb('#2a1a10')

def fill_stroke(ctx, fill, lw=4):
    ctx.set_source_rgb(*rgb(fill)); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(lw); ctx.stroke()

def ellipse(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()

def limb(ctx, pts, width, color):
    ctx.set_line_cap(1); ctx.set_line_join(1)  # round
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.set_source_rgb(*INK); ctx.set_line_width(width + 8); ctx.stroke_preserve()
    ctx.set_source_rgb(*rgb(color)); ctx.set_line_width(width); ctx.stroke()

def draw(ctx, look, x, y, s=1.0, t=0.0, pose='stand', talk=0.0,
         walk=0.0, face=1, blink_offset=0.0):
    """x,y = feet centre. s = scale (1.0 ~ 520px tall standing).
    pose: stand | sit | namaste | walk. talk: 0..1 mouth open. face: 1 right, -1 left."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * face, s)
    skin, cloth, cloth2 = look['skin'], look['cloth'], look['cloth2']
    sitting = pose == 'sit'
    bob = math.sin(walk * 2 * math.pi) * 6 if pose == 'walk' else math.sin(t * 1.6) * 2
    hip_y = -120 if sitting else -230
    sh_y = hip_y - 170 + bob
    fem = look.get('female')
    # legs
    if fem and not sitting:
        ctx.move_to(-56, hip_y - 20); ctx.line_to(56, hip_y - 20)
        ctx.curve_to(80, -120, 86, -40, 84, -8); ctx.line_to(-84, -8)
        ctx.curve_to(-86, -40, -80, -120, -56, hip_y - 20); ctx.close_path()
        fill_stroke(ctx, cloth)
        ctx.rectangle(-84, -34, 168, 22); fill_stroke(ctx, cloth2, 3)  # sari border
    elif sitting:
        ellipse(ctx, 0, -55, 150, 55); fill_stroke(ctx, cloth)  # crossed legs under dhoti
    else:
        sw = math.sin(walk * 2 * math.pi) * 28 if pose == 'walk' else 0
        limb(ctx, [(-28, hip_y + 20), (-28 + sw, -20)], 34, skin)
        limb(ctx, [(28, hip_y + 20), (28 - sw, -20)], 34, skin)
        for fx in (-28 + sw, 28 - sw):
            ellipse(ctx, fx + 12, -14, 30, 13); fill_stroke(ctx, skin, 3)
        # dhoti
        ctx.move_to(-62, hip_y - 10); ctx.line_to(62, hip_y - 10)
        ctx.line_to(70, -70); ctx.line_to(-70, -70); ctx.close_path()
        fill_stroke(ctx, cloth)
    # torso (bare chest + uttariya sash)
    ctx.move_to(-70, sh_y); ctx.curve_to(-80, sh_y + 80, -66, hip_y, -58, hip_y)
    ctx.line_to(58, hip_y); ctx.curve_to(66, hip_y, 80, sh_y + 80, 70, sh_y)
    ctx.close_path(); fill_stroke(ctx, look.get('chest', skin))
    if fem:  # blouse
        ctx.rectangle(-68, sh_y + 4, 136, 70); fill_stroke(ctx, look.get('blouse', cloth2), 3)
    ctx.move_to(-66, sh_y + 6); ctx.line_to(-40, sh_y - 4); ctx.line_to(60, hip_y - 8)
    ctx.line_to(34, hip_y + 2); ctx.close_path(); fill_stroke(ctx, cloth2, 3)
    if look.get('thread', True) and not fem:  # sacred thread
        ctx.move_to(-48, sh_y + 2); ctx.line_to(46, hip_y - 6)
        ctx.set_source_rgb(*rgb('#f4ecd8')); ctx.set_line_width(4); ctx.stroke()
    if look.get('mala'):
        for i in range(13):
            a = math.pi * (0.15 + 0.7 * i / 12)
            ellipse(ctx, math.cos(a) * 44, sh_y + 8 + math.sin(a) * 50, 7, 7)
            fill_stroke(ctx, look['mala'], 2)
    # arms
    if pose == 'namaste':
        limb(ctx, [(-66, sh_y + 14), (-40, sh_y + 90), (-6, sh_y + 60)], 30, skin)
        limb(ctx, [(66, sh_y + 14), (40, sh_y + 90), (6, sh_y + 60)], 30, skin)
        ctx.move_to(-10, sh_y + 72); ctx.line_to(0, sh_y + 10); ctx.line_to(10, sh_y + 72)
        ctx.close_path(); fill_stroke(ctx, skin, 3)
    elif sitting:
        g = math.sin(t * 2.2) * 10 * talk
        limb(ctx, [(-66, sh_y + 14), (-82, sh_y + 110), (-40, hip_y + 30)], 30, skin)
        limb(ctx, [(66, sh_y + 14), (96, sh_y + 90 - g), (120, sh_y + 30 - g)], 30, skin)
    else:
        sw = math.sin(walk * 2 * math.pi) * 22 if pose == 'walk' else 0
        limb(ctx, [(-66, sh_y + 14), (-78 - sw, sh_y + 100), (-72 - sw, sh_y + 175)], 30, skin)
        limb(ctx, [(66, sh_y + 14), (78 + sw, sh_y + 100), (72 + sw, sh_y + 175)], 30, skin)
        if look.get('staff'):
            ctx.move_to(92 + sw, sh_y - 120); ctx.line_to(80 + sw, -6)
            ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke_preserve()
            ctx.set_source_rgb(*rgb('#8a5a2b')); ctx.set_line_width(8); ctx.stroke()
    # neck + head
    hy = sh_y - 70
    ctx.rectangle(-20, sh_y - 34, 40, 40); fill_stroke(ctx, skin, 3)
    ctx.save(); ctx.translate(0, hy)
    if look.get('hair_back'):
        look['hair_back'](ctx)
    ellipse(ctx, 0, 0, 62, 74); fill_stroke(ctx, skin)
    ellipse(ctx, -62, 6, 12, 18); fill_stroke(ctx, skin, 3)  # ear
    # eyes with blink
    bl = (t + blink_offset) % 3.7 < 0.12
    for ex in (-8, 30):
        if bl:
            ctx.move_to(ex - 12, -8); ctx.line_to(ex + 12, -8)
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        else:
            ellipse(ctx, ex, -8, 11, look.get('eye_h', 12)); fill_stroke(ctx, '#fbf6ea', 3)
            ellipse(ctx, ex + 3, -7, 5, 6); ctx.set_source_rgb(*rgb(look.get('iris', '#3b2412'))); ctx.fill()
    for ex in (-8, 30):  # brows
        ctx.move_to(ex - 14, -28 + look.get('brow_tilt', 0)); ctx.line_to(ex + 14, -30)
        ctx.set_source_rgb(*rgb(look.get('brow', look['hair']))); ctx.set_line_width(look.get('brow_w', 6)); ctx.stroke()
    ctx.move_to(14, -4); ctx.line_to(26, 18); ctx.line_to(14, 20)  # nose
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    if fem:
        ellipse(ctx, 12, -42, 6, 6); ctx.set_source_rgb(*rgb(look.get('bindi', '#c0262c'))); ctx.fill()
    if look.get('tilak'):
        ctx.move_to(8, -50); ctx.line_to(8, -32)
        ctx.set_source_rgb(*rgb(look['tilak'])); ctx.set_line_width(6); ctx.stroke()
    # mouth
    mo = 2 + talk * 16
    ellipse(ctx, 12, 40, 14 if not fem else 11, mo / 2 + 1); fill_stroke(ctx, '#7a2e22' if not fem else '#a8323a', 3)
    if look.get('beard'):
        look['beard'](ctx, talk)
    if look.get('hair_front'):
        look['hair_front'](ctx)
    ctx.restore()
    ctx.restore()
