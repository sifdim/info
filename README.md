# موقع سيفديم

موقع `sifdim.sa` (Jekyll على GitHub Pages، والمحتوى من Pages CMS: ملفات `_data/`).

## الهوية: «ليل وسديم» (اعتمدها سعيد 2026-12-31)
- الألوان كلها في `assets/css/brand.css`: ليل `#141A3A`، أحمر السديم `#B3123B` (على الليل `#E0405F` للأشكال و`#EFB0BC` للكلام الصغير)، كريمي `#F1EFE7`. لا ذهبي ولا بنفسجي. الخط IBM Plex Sans Arabic.
- أسماء المتغيرات القديمة (`--sifdim-navy`، `--sifdim-gold`...) باقية عشان القوالب ولوحة التحكم ما تنكسر، بس قيمها صارت الجديدة. `_data/theme.yml` يقدر يغيّرها من اللوحة.
- ملفات الشعار من كت الهوية 2027 في `assets/img/sifdim/` (بدون تعديل). الشعار في الرأس من الإعدادات العامة (`logo`).
- العلامات الصغيرة معيّنات مثل نقاط الشعار، وخلفية البكسلات (`pixels-hero.svg` و`pixels-band.svg`) يرسمها `tools/pixels.py`.
- رمز الصفحة الرئيسية متحرك على ثلاث طبقات: أيقِظ، مكِّن، أطلِق (`index.html` + `.sigil` في `sifdim.css`).
- صورة المشاركة `assets/img/sifdim/og-sifdim.png`، مصدرها `tools/og/` (`node tools/og/render.cjs`).
- `tools/identity2027.py`: جدول تحويل كل لون قديم للونه الجديد (للمرجع).
- قبل التغيير: نسخة كاملة في ملفات مشروع Claude `backups-2026-12-31/sifdim-info-bafb4ef-before-identity-2027.zip`، وفي تاريخ git (commit `bafb4ef`). «مجرّة S» (PR #4) ما انتشرت على هذا الموقع.

## صفحات لها هويتها الخاصة (ما تغيرت ألوانها)
- `3d.html` و`artisans/`: بِكسلة. `saq.html`: ساق الجوري (شريك). `_layouts/product.html`: منتجات المزارعين. سيفديم يظهر فيها كتوقيع بس.
