# Day33 페이지 실측: 실습 01_basic mentor의 app/static 세 파일을 그대로 실제 Chrome에서 실행한다.
#  1) 정적 파일·입력 계약: 실습 app.main.create_app에 Runtime Stub을 주입하고 TestClient로 호출 (DB·GPU·LLM 없음)
#  2) 화면: 실습 tools/fixture_server(가상 응답 24개)에 Headless Chrome으로 질문을 전송 (실제 AI 실행 아님)
# 실행: uv run --no-project --with fastapi --with httpx --with pydantic --with python-dotenv --with sqlalchemy \
#        --with langchain --with langchain-core --with langchain-openai --with playwright python -B run.py
import importlib.metadata as md, json, platform, sys, threading
from pathlib import Path
PROJECT = Path(__file__).resolve().parents[5] / '05_LLM_RAG/20261202/mentor/01_basic/report-agent-service'
sys.path.insert(0, str(PROJECT))
from fastapi.testclient import TestClient
from playwright.sync_api import sync_playwright
from app.main import create_app
from tools.fixture_server import CASES, FixtureServer

out = {'env': {'python': platform.python_version(), 'fastapi': md.version('fastapi'), 'pydantic': md.version('pydantic')}}

# 1) 정적 파일·입력 계약
made = []
def runtime_factory():
    made.append(1)
    raise RuntimeError('이 실측에서는 Runtime을 만들지 않는다')
client = TestClient(create_app(runtime_factory), raise_server_exceptions=False, follow_redirects=False)
ASK = '/api/v1/agent/ask'
Q = '보고서 유형별 등록 건수를 알려줘.'
out['http'] = []
def req(label, method, path, **kw):
    r = client.request(method, path, **kw)
    ctype = r.headers.get('content-type', '').split(';')[0]
    code = r.json().get('error', {}).get('code') if ctype == 'application/json' else None
    out['http'].append({'label': label, 'method': method, 'path': path, 'http': r.status_code, 'type': ctype, 'code': code, 'runtime_created': len(made)})
req('화면', 'GET', '/')
req('CSS', 'GET', '/static/styles.css')
req('JS', 'GET', '/static/app.js')
req('환경 파일', 'GET', '/.env.example')
req('정적 경로 밖', 'GET', '/static/%2e%2e/main.py')
req('GET으로 업무 요청', 'GET', ASK)
req('Category 빈 문자열', 'POST', ASK, json={'question': Q, 'category_code': ''})
req('질문 4자', 'POST', ASK, json={'question': 'RAG?', 'category_code': None})
req('정의하지 않은 필드', 'POST', ASK, json={'question': Q, 'category_code': None, 'sql': 'SELECT 1'})
req('JSON이 아닌 Body', 'POST', ASK, content='question=RAG', headers={'Content-Type': 'application/x-www-form-urlencoded'})

# 2) 화면
server = FixtureServer(('127.0.0.1', 0), root=PROJECT, delay=.4)
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{server.server_address[1]}'
READ = '''() => { const t = id => document.getElementById(id).innerText.trim();
  const b = document.getElementById('send'), r = document.getElementById('result');
  return {state: document.getElementById('notice').dataset.state, notice: t('notice'), result_hidden: r.hidden,
    send: b.textContent, locked: b.disabled || document.getElementById('question').disabled,
    answer: t('answer'), sources: t('sources').slice(0, 300), trace: t('trace').slice(0, 300),
    tool_results: t('tool-results').slice(0, 300), meta: t('meta'), images: r.querySelectorAll('img,script').length} }'''
def select(case):
    server.case, server.calls, server.last = case, 0, None
def fill(page, case):
    page.fill('#question', CASES[case]['question'])
    page.select_option('#category', CASES[case].get('category_code') or '')
def wait(page):
    page.wait_for_function("!['idle','loading'].includes(document.getElementById('notice').dataset.state)")
    page.wait_for_function("!document.getElementById('send').disabled")
with sync_playwright() as p:
    browser = p.chromium.launch(channel='chrome')
    out['env']['chrome'] = browser.version
    page = browser.new_page()
    page.goto(base + '/')
    out['idle'] = page.evaluate(READ)
    out['ui'] = {}
    for case, c in CASES.items():
        select(case); fill(page, case); page.click('#send'); wait(page)
        out['ui'][case] = {'label': c['label'], 'http': c['http'], 'calls': server.calls, 'payload_matches': (server.last or {}).get('payload_matches'), **page.evaluate(READ)}
    # 처리 중 화면과 중복 제출
    select('count'); fill(page, 'count'); page.click('#send')
    loading = page.evaluate(READ)
    page.evaluate("document.getElementById('ask-form').dispatchEvent(new Event('submit', {cancelable: true}))")
    wait(page)
    out['double_submit'] = {'loading': loading, 'calls': server.calls}
    # 정상 결과 뒤 실패: 이전 결과가 남는가
    before = page.evaluate(READ)
    select('timeout'); fill(page, 'timeout'); page.click('#send'); wait(page)
    out['stale'] = {'before_hidden': before['result_hidden'], 'after': page.evaluate(READ)}
    # 화면에서 막은 입력
    select('count'); page.fill('#question', ' RAG '); page.click('#send')
    out['short'] = {'calls': server.calls, **page.evaluate(READ)}
    browser.close()
server.shutdown()
Path(__file__).with_name('result.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(json.dumps({k: out[k] for k in ('env', 'http')}, ensure_ascii=False))
for k, v in out['ui'].items(): print(k, v['http'], v['state'], '|', v['notice'], '| hidden', v['result_hidden'], 'locked', v['locked'], 'calls', v['calls'], v['payload_matches'], 'img', v['images'])
print(out['double_submit']['loading']['state'], out['double_submit']['loading']['send'], out['double_submit']['calls'], out['stale']['after']['result_hidden'], out['short']['calls'], out['short']['notice'])
