"""ページで使う文字だけを抜き出した書体を作る。文章を変えたら実行する。

    python -m pip install fonttools brotli
    python -X utf8 docs/arima-lp/gp/handoff/build_fonts.py ShipporiMinchoB1-Bold.ttf ShipporiMinchoB1-ExtraBold.ttf

元の書体（SIL Open Font License）: https://github.com/google/fonts/tree/main/ofl/shipporiminchob1
"""
import html, pathlib, re, subprocess, sys

out = pathlib.Path(__file__).resolve().parents[4] / 'arima' / 'gp'
h = re.sub(r'<(script|style)[\s\S]*?</\1>', '', (out / 'index.html').read_text(encoding='utf-8'))
text = html.unescape(re.sub(r'<[^>]+>', '', h)) + ''.join(map(chr, range(32, 127)))
text = ''.join(sorted(set(text) - {'\n', '\r', '\t'}))
for src, w in zip(sys.argv[1:3], (700, 800)):
    subprocess.run([sys.executable, '-m', 'fontTools.subset', src, '--text=' + text, '--layout-features=*',
                    '--flavor=woff2', f'--output-file={out / "fonts" / f"shippori-b1-{w}.woff2"}'], check=True)
