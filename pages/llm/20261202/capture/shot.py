# 요약 페이지의 화면 사진: 실습 01_basic mentor의 app/static을 fixture_server(가상 응답 count)로 띄워 찍는다. 실제 DB·GPU·LLM 없음.
# 실행: uv run --no-project --with playwright --with pillow python -B shot.py
import io, json, sys, threading
from pathlib import Path
PROJECT = Path(__file__).resolve().parents[5] / '05_LLM_RAG/20261202/mentor/01_basic/report-agent-service'
sys.path.insert(0, str(PROJECT))
from PIL import Image
from playwright.sync_api import sync_playwright
from tools.fixture_server import CASES, FixtureServer
HERE = Path(__file__).parent
server = FixtureServer(('127.0.0.1', 0), root=PROJECT, case='count', delay=.1)
threading.Thread(target=server.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome')
    page = b.new_page(viewport={'width': 600, 'height': 800}, device_scale_factor=2, color_scheme='light')
    page.goto(f'http://127.0.0.1:{server.server_address[1]}/')
    page.fill('#question', CASES['count']['question'])
    page.click('#send')
    page.wait_for_function("document.getElementById('notice').dataset.state === 'completed'")
    page.evaluate('document.activeElement.blur()')
    page.mouse.move(0, 0)
    raw = page.screenshot(full_page=True)
    out = page.evaluate('''() => { const W = document.documentElement.scrollWidth, H = document.documentElement.scrollHeight, r = {};
      for (const id of ['category', 'question', 'send', 'notice', 'answer', 'sources', 'trace', 'tool-results', 'meta']) {
        const b = document.getElementById(id).getBoundingClientRect();
        r[id] = {left: +(b.left / W * 100).toFixed(2), top: +((b.top + scrollY) / H * 100).toFixed(2), right: +(b.right / W * 100).toFixed(2)}; }
      return r; }''')
    b.close()
server.shutdown()
img = Image.open(io.BytesIO(raw)).convert('RGB')
img.save(HERE / 'ui_count.webp', quality=82, method=6)
(HERE / 'shot.json').write_text(json.dumps({'size': img.size, 'calls': server.calls, 'boxes': out}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(img.size, (HERE / 'ui_count.webp').stat().st_size, out)
