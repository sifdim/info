"""ألوان هوية سيفديم «ليل وسديم» (اعتمدها سعيد 2026-12-31) على موقع sifdim.sa.
يحوّل ألوان النسخة اللي قبلها (بنفسجي/نجمة ذهبية) للّون الجديد في CSS والقوالب. شغّلته مرة وحدة، ومحفوظ للمرجع.
الاستخدام: python3 tools/identity2027.py ملف1 ملف2 ...
"""
import re, sys

MAP = {
    # الأساسية: ليل، أحمر السديم (على الليل أفتح)، كريمي
    "14102E": "141A3A", "F2B84B": "E0405F", "7A60F2": "E0405F", "6B4EE6": "B3123B", "5A3ED6": "B3123B",
    "F5F2FB": "F1EFE7", "ECE7FB": "E6E1D3", "F6CD7A": "EFB0BC", "F8E3B0": "F7D9E0",
    # درجات الليل
    "2A2350": "2A3156", "3B2F9A": "5C0B36", "2E2756": "2C3459", "1E1840": "1D2448", "1A1538": "1B2145",
    "17122F": "161C3C", "0E0B22": "0D1126", "3D3570": "3F4870", "120E28": "101530", "241D4A": "222950",
    # الرماديات والكريمي
    "3A3557": "3B3F55", "5D5880": "5A5E75", "E6E1F3": "DEDACD", "E2DDF0": "DEDACD", "C9C3E0": "C9CAD3",
    "9690B5": "A6A8BA", "B9B2DD": "B7B9C8", "A49EC4": "A6A8BA", "807A9F": "80839A", "2E2A45": "2B3047",
    "DEDAEC": "DCDBD6", "1C1830": "181D38", "E9E5F5": "E9E6DC", "FBFAFE": "FBFAF6", "F1EEFA": "F1EFE7",
    "F6F3FC": "F7F5EE", "F3F0FA": "F1EFE7", "FAF8FD": "FAF9F4", "D9D3EA": "D8D4C6", "F7F4FC": "F7F5EE",
}
RGB = {"20,16,46": "20,26,58", "242,184,75": "224,64,95", "18,14,40": "16,21,48", "250,248,253": "250,249,244", "107,78,230": "179,18,59"}


def conv(t):
    def hx(m):
        n = MAP.get(m.group(2).upper())
        if not n:
            return m.group(0)
        return m.group(1) + (n if m.group(2) == m.group(2).upper() else n.lower())
    t = re.sub(r"(#|%23)([0-9A-Fa-f]{6})\b", hx, t)
    for a, b in RGB.items():
        t = t.replace(a, b)
    # زر أو شريط معبّى باللمسة وكلامه ليل ← كريمي وكلامه ليل (الأحمر الفاتح ما يشيل كلام صغير)
    def rule(m):
        b = m.group(0)
        for g, n in (("--sifdim-gold", "--sifdim-navy"), ("--gold", "--navy")):
            if f"background:var({g})" in b and re.search(r"(?<![-\w])color:var\(" + n + r"\)", b):
                b = b.replace(f"background:var({g})", "background:var(--cream,#F1EFE7)").replace(f"border-color:var({g})", "border-color:var(--cream,#F1EFE7)")
        # نص صغير على الليل ← وردي الشعار (تباين 9)
        return re.sub(r"(?<![-\w])color:var\(--(sifdim-)?gold\)", "color:var(--rose,#EFB0BC)", b)
    return re.sub(r"\{[^{}]*\}", rule, t)


if __name__ == "__main__":
    for f in sys.argv[1:]:
        s = open(f, encoding="utf-8").read(); t = conv(s)
        if t != s:
            open(f, "w", encoding="utf-8").write(t); print("✓", f)
