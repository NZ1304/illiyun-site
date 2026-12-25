"""Boucles du ciel pour le site, à partir des vidéos de l'app.

    python outils/ciel.py <dépôt qurapp>

Écrit assets/ciel/<moment>-p.mp4 / .jpg (téléphone, 720 × 1280) et
<moment>-l.mp4 / .jpg (ordinateur, 1600 × 900). L'image d'attente est la
première de la boucle : la vidéo prend sa place sans saut.

- Horizon au même endroit pour les cinq ciels : 58,5 % de la hauteur sur
  téléphone (titre et bouton tiennent dessous), 68 % sur ordinateur.
- Nuit sur téléphone : la vidéo a l'horizon plus bas (73 %) ; les nuages sont
  agrandis peu à peu vers le bas, comme s'ils étaient plus proches.
- Ordinateur : l'image est élargie en étirant peu à peu les bords ; au centre,
  le soleil et la lune restent ronds.
Demande opencv-python, numpy, pillow et ffmpeg.
"""
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

APP = Path(sys.argv[1]) / "assets/videos"
SORTIE = Path(__file__).resolve().parent.parent / "assets/ciel"
SEULS = sys.argv[2].split(",") if len(sys.argv) > 2 else None
# Hauteur de l'horizon dans la vidéo d'origine (1080 × 1920).
HORIZON = {"fajr": 0.615, "day": 0.6, "asr": 0.6, "maghrib": 0.6, "night": 0.73}
CRF = {"night": "26"}  # sinon 24


def telephone(m: str):
    w, h, cible = 720, 1280, 0.585
    s = 1080 / w  # pixels d'origine par pixel
    yh = HORIZON[m] * 1920
    ho = cible * h
    y = np.arange(h) + 0.5
    sous = np.maximum(0, y - ho)
    # Sous l'horizon : pas vertical 1/z(y), z croît vers le bas pour que la
    # dernière ligne tombe sur le bas de la vidéo.
    besoin = (h - ho) * s
    dispo = 1919 - yh
    k = 0.0
    if besoin > dispo:
        lo, hi = 0.0, 8.0
        for _ in range(60):
            k = (lo + hi) / 2
            v = np.cumsum(s / (1 + k * (sous / (h - ho))) * (sous > 0))[-1]
            lo, hi = (k, hi) if v > dispo else (lo, k)
    z = 1 + k * (sous / (h - ho))
    ys = np.where(y <= ho, yh - (ho - y) * s, yh + np.cumsum(s / z * (sous > 0)))
    x = np.arange(w) + 0.5 - w / 2
    xs = 540 + x[None, :] * s / z[:, None]
    ys = np.repeat(np.clip(ys, 0, 1919)[:, None], w, 1)
    return xs.astype(np.float32), ys.astype(np.float32), (w, h)


def ordinateur(m: str):
    w, h, cible = 1600, 900, 0.68
    centre = 0.9 if m == "night" else 1.05  # pixels rendus par pixel d'origine
    u = (np.arange(w) + 0.5 - w / 2) / (w / 2)
    a = (w / 2) / centre
    b = a - 539
    xs = 540 + a * u - b * u * np.abs(u)
    ys = HORIZON[m] * 1920 + (np.arange(h) + 0.5 - cible * h) / centre
    ys = np.clip(ys, 0, 1919)
    return (
        np.repeat(xs[None, :], h, 0).astype(np.float32),
        np.repeat(ys[:, None], w, 1).astype(np.float32),
        (w, h),
    )


for m in HORIZON:
    if SEULS and m not in SEULS:
        continue
    for nom, forme in (("p", telephone), ("l", ordinateur)):
        mx, my, (w, h) = forme(m)
        m1, m2 = cv2.convertMaps(mx, my, cv2.CV_16SC2)
        lecture = cv2.VideoCapture(str(APP / f"sky-{m}-loop.mp4"))
        ips = lecture.get(cv2.CAP_PROP_FPS)
        video = SORTIE / f"{m}-{nom}.mp4"
        p = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
             "-s", f"{w}x{h}", "-r", str(ips), "-i", "-", "-an", "-c:v", "libx264",
             "-preset", "slow", "-crf", CRF.get(m, "24"), "-tune", "animation",
             "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(video)],
            stdin=subprocess.PIPE,
        )
        n = 0
        while True:
            ok, f = lecture.read()
            if not ok:
                break
            g = cv2.cvtColor(cv2.remap(f, m1, m2, cv2.INTER_CUBIC), cv2.COLOR_BGR2RGB)
            if n == 0:
                Image.fromarray(g).save(SORTIE / f"{m}-{nom}.jpg", quality=74, progressive=True)
            p.stdin.write(g.tobytes())
            n += 1
        p.stdin.close()
        p.wait()
        print(m, nom, n, "images,", video.stat().st_size // 1024, "Kio", flush=True)
