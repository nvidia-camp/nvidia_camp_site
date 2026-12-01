# Day33 요약 페이지: template.html + capture 기록(사진·좌표) → index.html. 스타일은 Day32 페이지와 같게 쓴다.
import base64, json
from pathlib import Path
H = Path(__file__).parent
css = (H.parent / '20261201/index.html').read_text(encoding='utf-8').split('<style>')[1].split('</style>')[0]
box = json.loads((H / 'capture/shot.json').read_text(encoding='utf-8'))['boxes']
# 번호 표시: (번호, 영역 id, 세로 보정 %)
PINS = [(1, 'category', 0), (2, 'question', 0), (3, 'send', 1.1), (4, 'notice', 0), (5, 'answer', 0), (6, 'sources', 0), (7, 'trace', 0), (8, 'tool-results', 0), (9, 'meta', 0)]
pins = ''.join(f'<span class="pin" style="top:{box[i]["top"] + d:.2f}%;left:{box[i]["right"] + (5 if i == "send" else 0)}%" aria-hidden="true">{n}</span>' for n, i, d in PINS)
img = 'data:image/webp;base64,' + base64.b64encode((H / 'capture/ui_count.webp').read_bytes()).decode()
t = (H / 'template.html').read_text(encoding='utf-8')
(H / 'index.html').write_text(t.replace('/*CSS*/', css.strip()).replace('{{PINS}}', pins).replace('{{IMG}}', img), encoding='utf-8')
