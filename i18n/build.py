#!/usr/bin/env python3
"""언어별 정적 소개 페이지를 만든다 (JS 없음).

  python3 i18n/build.py

i18n/template.html + i18n/<언어>.json  →  public/index.html (한국어, 기본)
                                          public/<언어>/index.html (그 밖의 언어)
빠진 키가 있으면 멈춘다.
"""
import json, re, sys, html
from pathlib import Path

HERE = Path(__file__).resolve().parent
PUBLIC = HERE.parent / 'public'

# 순서 = 언어 메뉴 순서. (코드, 자기 언어 이름, 쓰기 방향, og:locale)
LANGS = [
    ('ko', '한국어', 'ltr', 'ko_KR'),
    ('en', 'English', 'ltr', 'en_US'),
    ('zh', '中文', 'ltr', 'zh_CN'),
    ('es', 'Español', 'ltr', 'es_ES'),
    ('hi', 'हिन्दी', 'ltr', 'hi_IN'),
    ('ar', 'العربية', 'rtl', 'ar_AR'),
    ('fr', 'Français', 'ltr', 'fr_FR'),
    ('pt', 'Português', 'ltr', 'pt_BR'),
    ('ru', 'Русский', 'ltr', 'ru_RU'),
    ('id', 'Bahasa Indonesia', 'ltr', 'id_ID'),
    ('bn', 'বাংলা', 'ltr', 'bn_BD'),
    ('ur', 'اردو', 'rtl', 'ur_PK'),
    ('de', 'Deutsch', 'ltr', 'de_DE'),
    ('ja', '日本語', 'ltr', 'ja_JP'),
    ('vi', 'Tiếng Việt', 'ltr', 'vi_VN'),
]

GLOBE = ('<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><circle cx="12" cy="12" r="9.5" fill="none" stroke="currentColor" stroke-width="1.8"/>'
         '<path d="M2.5 12h19M12 2.5c2.6 2.8 3.9 6 3.9 9.5s-1.3 6.7-3.9 9.5c-2.6-2.8-3.9-6-3.9-9.5s1.3-6.7 3.9-9.5z" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>')

DEVICES_GENERIC = '''      <p class="eyebrow reveal">{{dv_eyebrow}}</p>
      <h2 class="reveal">{{dv_h2}}</h2>
      <ul class="products">
        <li class="reveal"><p class="tier">{{dv1_tier}}</p><h3>{{dv1_t}}</h3><p>{{dv1_d}}</p></li>
        <li class="reveal best"><p class="tier">{{dv2_tier}}</p><h3>{{dv2_t}}</h3><p>{{dv2_d}}</p></li>
        <li class="reveal"><p class="tier">{{dv3_tier}}</p><h3>{{dv3_t}}</h3><p>{{dv3_d}}</p></li>
        <li class="reveal"><p class="tier">{{dv4_tier}}</p><h3>{{dv4_t}}</h3><p>{{dv4_d}}</p></li>
      </ul>
      <h3 class="sub reveal">{{dv_power_t}}</h3>
      <p class="reveal">{{dv_power_d}}</p>
      <p class="note reveal">{{dv_note}}</p>'''


def href(code, root):
    return f'{root}{"" if code == "ko" else code + "/"}'


def render(code, name, direction, locale, strings, template):
    root = '' if code == 'ko' else '../'
    s = dict(strings)
    s.update(lang=code, dir=direction, root=root, og_locale=locale)
    s['alternates'] = '\n'.join(
        f'<link rel="alternate" hreflang="{c}" href="{href(c, root) or "./"}">' for c, *_ in LANGS
    ) + f'\n<link rel="alternate" hreflang="x-default" href="{href("ko", root) or "./"}">'
    items = ''.join(
        f'<li><a href="{href(c, root) or "./"}" hreflang="{c}" lang="{c}"'
        + (' aria-current="page"' if c == code else '') + f'>{html.escape(n)}</a></li>'
        for c, n, *_ in LANGS)
    s['langmenu'] = (f'<details class="lang"><summary aria-label="{html.escape(s["lang_label"])}">{GLOBE}'
                     f'<span>{html.escape(name)}</span></summary><ul>{items}</ul></details>')
    s['devices'] = (HERE / 'devices-ko.html').read_text(encoding='utf-8').rstrip('\n') if code == 'ko' else DEVICES_GENERIC
    vn = s.get('video_note', '')
    s['video_note'] = f'<p class="video-note">{vn}</p>' if vn else ''

    out = template
    for _ in range(2):  # devices 블록 안의 {{키}} 까지 채우기
        out = re.sub(r'\{\{(\w+)\}\}', lambda m: lookup(m.group(1), s, code), out)
    return out


def lookup(key, s, code):
    if key not in s:
        sys.exit(f'[{code}] 빠진 키: {key}')
    return s[key]


def main():
    template = (HERE / 'template.html').read_text(encoding='utf-8')
    base_keys = None
    only = set(sys.argv[1:])  # 예: build.py ko en  (시험용)
    for code, name, direction, locale in LANGS:
        if only and code not in only:
            continue
        strings = json.loads((HERE / f'{code}.json').read_text(encoding='utf-8'))
        keys = set(strings) - {k for k in strings if k.startswith('dv')}
        if base_keys is None:
            base_keys = keys
        elif keys != base_keys:
            sys.exit(f'[{code}] 키가 한국어와 다름: 빠짐 {sorted(base_keys - keys)} 남음 {sorted(keys - base_keys)}')
        page = render(code, name, direction, locale, strings, template)
        target = PUBLIC / 'index.html' if code == 'ko' else PUBLIC / code / 'index.html'
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page, encoding='utf-8')
        print('ok', code, target.relative_to(PUBLIC.parent))


if __name__ == '__main__':
    main()
