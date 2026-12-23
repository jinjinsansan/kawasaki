"""ページで使う文字だけを抜き出した書体を作る。文章を変えたら実行する。

    python -m pip install fonttools brotli
    python -X utf8 frankel/docs/handoff/build_fonts.py ShipporiMincho-Medium.ttf ShipporiMincho-SemiBold.ttf

元の書体（SIL Open Font License）: https://github.com/google/fonts/tree/main/ofl/shipporimincho
"""
import html, pathlib, re, subprocess, sys

out = pathlib.Path(__file__).resolve().parents[2] / 'nenmatsu'
text = ''
for f in out.glob('*.html'):
    h = f.read_text(encoding='utf-8')
    text += html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'<(script|style)[\s\S]*?</\1>', '', h)))
text = ''.join(sorted(set(text + ''.join(map(chr, range(32, 127)))) - {'\n', '\r', '\t'}))
for src, w in zip(sys.argv[1:3], (500, 600)):
    subprocess.run([sys.executable, '-m', 'fontTools.subset', src, '--text=' + text, '--layout-features=*',
                    '--flavor=woff2', f'--output-file={out / "fonts" / f"shippori-{w}.woff2"}'], check=True)
