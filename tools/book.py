#!/usr/bin/env python3
"""ابزار کار با متن کتاب (فقط کتابخانهٔ استاندارد پایتون ۳٫۸ به بالا).

  python3 tools/book.py verify            بررسی سلامت منبع (همان چیزی که CI اجرا می‌کند)
  python3 tools/book.py verify --update   پس از ویرایش عمدی، SHA-256 فایل‌های تغییرکرده را در MANIFEST تازه می‌کند
  python3 tools/book.py join [خروجی]      اتصال فایل‌های فصل‌ها در یک HTML (پیش‌فرض: build/book.content.html)
  python3 tools/book.py glossary          ساخت دوبارهٔ docs/glossary.md از book/data/glossary.json
  python3 tools/book.py stats             شمارش فصل، کد، جدول، تصویر و اصطلاح
"""
import sys, os, re, json, hashlib, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(ROOT, 'book')
P = lambda *a: os.path.join(ROOT, *a)

def sha(b): return hashlib.sha256(b).hexdigest()
def load(p): return json.load(open(p, encoding='utf-8'))
def manifest(): return load(P('book', 'MANIFEST.json'))

def read_files(man):
    out = []
    for rel in man['join_order']:
        out.append((rel, open(P(rel), 'rb').read()))
    return out

def cmd_verify(update=False):
    man = manifest(); errs = []; notes = []
    known = {f['path']: f for f in man['files']}
    chunks = []
    for rel in man['join_order']:
        if not os.path.isfile(P(rel)): errs.append('فایل نیست: ' + rel); continue
        b = open(P(rel), 'rb').read(); chunks.append(b)
        f = known[rel]
        if sha(b) != f['sha256'] or len(b) != f['bytes']:
            if update: f['sha256'] = sha(b); f['bytes'] = len(b); notes.append('تازه شد: ' + rel)
            else: errs.append('تغییر کرده (در MANIFEST ثبت نیست): %s ← پس از ویرایش عمدی «verify --update» را اجرا کنید' % rel)
        try: b.decode('utf-8')
        except UnicodeDecodeError: errs.append('UTF-8 معتبر نیست: ' + rel)
        if b'\r' in b: errs.append('نویسهٔ CR (پایان خط ویندوز) در %s؛ فقط LF مجاز است' % rel)
    for d in ('front', 'chapters', 'appendices'):
        for n in sorted(os.listdir(P('book', d))):
            rel = 'book/%s/%s' % (d, n)
            if n.endswith('.html') and rel not in known: errs.append('فایل در join_order نیست: ' + rel)
    html = b''.join(chunks).decode('utf-8', 'replace')
    ids = [m.group(1) for m in re.finditer(r'<div class="sect1[^"]*">\s*<h2 id="([^"]+)"', html)]
    toc = load(P('book', 'data', 'toc.json'))
    if ids != [t['id'] for t in toc]: errs.append('ترتیب/شناسهٔ واحدها با book/data/toc.json نمی‌خواند')
    if html.count('<h1 class="sect0"') != 1: errs.append('عنوان اصلی (sect0) باید دقیقاً یکی باشد')
    opens, closes = len(re.findall(r'<div\b', html)), len(re.findall(r'</div>', html))
    if opens != closes: errs.append('تعداد <div> باز (%d) و بسته (%d) برابر نیست' % (opens, closes))
    if sha(b''.join(chunks)) == man['v1_0_0_joined_sha256']: notes.append('متن کتاب دقیقاً برابر انتشار v1.0.0 است')
    else: notes.append('متن کتاب پس از v1.0.0 ویرایش شده است (در CHANGELOG ثبت کنید)')
    imgs = load(P('book', 'data', 'images.json')); used = set(re.findall(r'<img[^>]*\ssrc="images/([^"]+)"', html))
    if used - set(imgs): errs.append('تصویرِ ناشناس در متن: ' + ', '.join(sorted(used - set(imgs))[:5]))
    if os.path.isdir(P('images')):
        miss = [n for n in sorted(used) if not os.path.isfile(P('images', n))]
        if miss: errs.append('%d تصویر در images/ نیست: %s' % (len(miss), ', '.join(miss[:5])))
        else: notes.append('همهٔ %d تصویرِ استفاده‌شده در images/ هست' % len(used))
    else: notes.append('پوشهٔ images/ در این کپی نیست؛ بررسی وجود تصویرها رد شد')
    gl = load(P('book', 'data', 'glossary.json')); seen = set()
    for e in gl:
        if not e.get('en') or not e.get('fa'): errs.append('مدخل ناقص در واژه‌نامه: %r' % e)
        k = e['en'].lower()
        if k in seen: errs.append('مدخل تکراری در واژه‌نامه: ' + e['en'])
        seen.add(k)
    if update and not errs:
        json.dump(man, open(P('book', 'MANIFEST.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); open(P('book', 'MANIFEST.json'), 'a').write('\n')
    for n in notes: print('·', n)
    for e in errs: print('✘', e)
    print('verify: %d فایل، %d واحد، %d اصطلاح | %s' % (len(man['join_order']), len(ids), len(gl), 'خطا: %d' % len(errs) if errs else 'سالم'))
    return 1 if errs else 0

def cmd_join(out=None):
    man = manifest(); out = out or P('build', 'book.content.html'); os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    data = b''.join(b for _, b in read_files(man)); open(out, 'wb').write(data)
    print('نوشته شد:', os.path.relpath(out, ROOT), '|', len(data), 'بایت | sha256', sha(data)); return 0

def cmd_stats():
    man = manifest(); html = b''.join(b for _, b in read_files(man)).decode('utf-8')
    gl = load(P('book', 'data', 'glossary.json'))
    print('واحدها:', len(re.findall(r'<div class="sect1[ "]', html)), '| بخش‌ها (sect2):', html.count('<div class="sect2'),
          '| بلوک کد:', html.count('<pre'), '| جدول:', html.count('<table'), '| تگ تصویر:', html.count('<img'), '| اصطلاح:', len(gl)); return 0

def cmd_glossary():
    gl = sorted(load(P('book', 'data', 'glossary.json')), key=lambda e: e['en'].lower()); by = collections.OrderedDict()
    for e in gl:
        c = e['en'][0].upper(); c = c if c.isalpha() else '#'; by.setdefault(c, []).append(e)
    esc = lambda s: s.replace('|', '\\|').replace('\n', ' ')
    L = ['# واژه‌نامهٔ انگلیسی به فارسی — شیرجه در سیستم‌ها', '',
         'واژه‌نامهٔ ترجمهٔ فارسی کتاب *Dive into Systems* با %d اصطلاح. این صفحه از `book/data/glossary.json` ساخته می‌شود (`python3 tools/book.py glossary`)؛ برای اصلاح، همان فایل را ویرایش کنید. نسخهٔ جست‌وجوپذیر: [diveintosystems.ir/glossary](https://diveintosystems.ir/glossary/).' % len(gl), '',
         'پرش به حرف: ' + ' · '.join('[%s](#%s)' % (c, 'sec-' + (c.lower() if c != '#' else 'other')) for c in by), '']
    for c, es in by.items():
        L += ['<a id="sec-%s"></a>' % (c.lower() if c != '#' else 'other'), '', '## %s' % c, '', '| English | فارسی | شکل‌های دیگر |', '|---|---|---|']
        for e in es:
            alt = '، '.join(e.get('en_variants', []) + e.get('fa_variants', []))
            L.append('| %s | %s | %s |' % (esc(e['en']), esc(e['fa']), esc(alt)))
        L.append('')
    L += ['---', '', '[بازگشت به صفحهٔ اصلی](../README.md)', '']
    os.makedirs(P('docs'), exist_ok=True); open(P('docs', 'glossary.md'), 'w', encoding='utf-8').write('\n'.join(L))
    print('docs/glossary.md:', len(gl), 'مدخل'); return 0

def main(a):
    if not a or a[0] in ('-h', '--help'): print(__doc__); return 0
    c = a[0]
    if c == 'verify': return cmd_verify('--update' in a)
    if c == 'join': return cmd_join(a[1] if len(a) > 1 else None)
    if c == 'glossary': return cmd_glossary()
    if c == 'stats': return cmd_stats()
    print(__doc__); return 2

if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
