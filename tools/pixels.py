"""نمط «تفتّت البكسلات» من ذيل حرف S في شعار سيفديم: خلفية الرأس وشريط الفوتر.
التشغيل: python3 tools/pixels.py   (ثابت: نفس الرسم كل مرة)"""
import os, random
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets/img/sifdim")
STOPS = [(0, (0x5C, 0x0B, 0x36)), (.45, (0xB3, 0x12, 0x3B)), (1, (0xE0, 0x40, 0x5F))]


def mix(t):
    for (a, ca), (b, cb) in zip(STOPS, STOPS[1:]):
        if t <= b:
            k = (t - a) / (b - a)
            return "#%02X%02X%02X" % tuple(round(x + (y - x) * k) for x, y in zip(ca, cb))
    return "#E0405F"


def cells(w, h, s, dens, seed):
    """مربعات على شبكة: الاحتمال والحجم من dens(x,y) بين 0 و1. نجمع كل لون في مسار واحد عشان الملف يصير خفيف."""
    r = random.Random(seed); paths = {}
    for y in range(0, h, s):
        for x in range(0, w, s):
            d = max(0, min(1, dens(x / w, y / h)))
            if r.random() < d:
                q = round(s * (.42 + .4 * d)); o = (s - q) // 2
                paths.setdefault(mix(round(d * 6) / 6), []).append(f"M{x+o} {y+o}h{q}v{q}h-{q}z")
    return "".join(f'<path fill="{c}" d="{"".join(p)}"/>' for c, p in sorted(paths.items()))


def save(name, w, h, body):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>\n')


if __name__ == "__main__":
    # الرأس: أكثف تحت يسار (مكان ذيل الـ S) ويتلاشى باتجاه الكلام
    save("pixels-hero.svg", 1200, 700, cells(1200, 700, 20, lambda x, y: (1 - x * 1.25) * .95 * (y ** 1.5) - .06, 7))
    # شريط الفوتر: كثيف تحت ويتفتّت لفوق
    save("pixels-band.svg", 2400, 240, cells(2400, 240, 24, lambda x, y: (y ** 1.5) * (1.15 - .7 * x), 11))
