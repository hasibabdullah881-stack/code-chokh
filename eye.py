import numpy as np
from PIL import Image, ImageDraw

DOT = 5        # ekta dot er size (pixel)
PETALS = 5     # chokher majhe fuler papri koyta
SPIN = 0.14    # ghurnon er speed
GREY = 225     # dot er ujjolota

W, H = 720, 720
CX, CY = W // 2, H // 2
EYE_W, EYE_H = 300, 150      # chokher lomba/chowra
IRIS_R = 105                 # iris er radius
PUPIL_R = 38                 # kalo moni

def petal(phi, t):
    return 0.55 + 0.45 * np.cos(PETALS * (phi - SPIN * t))

def frame(t):
    img = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(img)
    step = DOT * 2
    for y in range(step, H, step):
        for x in range(step, W, step):
            dx, dy = x - CX, y - CY
            # chokher akriti (badam shape)
            eye = (dx / EYE_W) ** 2 + (dy / EYE_H) ** 2
            if eye > 1:
                continue
            r = np.hypot(dx, dy)
            phi = np.arctan2(dy, dx)
            if r < PUPIL_R:
                bright = 0.05
            elif r < IRIS_R:
                p = petal(phi, t)
                ring = 1 - abs(r - IRIS_R * 0.62) / (IRIS_R * 0.38)
                bright = max(0.0, p * ring)
            else:
                bright = 0.85 - 0.35 * eye
            # chhoto sada highlight
            if np.hypot(dx + 34, dy + 34) < 16:
                bright = 1.0
            rad = max(1, DOT * bright)
            g = int(GREY * bright)
            d.ellipse([x - rad, y - rad, x + rad, y + rad], fill=(g, g, g))
    return img

frames = [frame(t / 10) for t in range(40)]
frames[0].save("eye.gif", save_all=True, append_images=frames[1:],
               duration=100, loop=0)
print("eye.gif banano shesh")
