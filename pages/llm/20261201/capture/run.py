# Day32 페이지 실측: 실습 01_basic mentor 코드를 그대로 import해 DB·GPU·LLM 없이 실행한다.
# COUNT 비교만 메모리 SQLite에서 실행(교육용 고정 행). Repository와 Chat Model만 Stub으로 주입(DI)하고, Scope·Tool·create_agent·Ledger·Validator는 원본 코드다.
# 실행: uv run --no-project --with fastapi --with sqlalchemy --with pydantic --with python-dotenv \
#        --with langchain --with langchain-core --with langchain-openai python -B run.py
import json, platform, sqlite3, sys, importlib.metadata as md
from pathlib import Path
from types import SimpleNamespace
PROJECT = Path(__file__).resolve().parents[5] / '05_LLM_RAG/20261201/mentor/01_basic/report-agent-service'
sys.path.insert(0, str(PROJECT))
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage
from pydantic import ValidationError
from app.agent import AgentService
from app.schemas.tool_inputs import TitleSearchInput
from app.services.errors import ServiceError
from app.services.metrics import Meter
from app.services.task import RequestScope, task_spec
from tests.helpers import Repo

out = {'env': {'python': platform.python_version(), **{p: md.version(p) for p in ('langchain', 'langchain-core', 'pydantic')}}}
QS = ['보고서 63번의 현재 인덱싱 상태를 알려줘.', '보고서 63번의 핵심 내용과 현재 인덱싱 상태를 알려줘.',
      '제목에 RAG가 들어간 보고서를 찾아줘.', '제목에 RAG가 들어간 보고서를 찾아서 첫 번째 보고서의 상세 내용을 보여줘.',
      '유형별 보고서 건수를 알려줘.', '보고서 63번의 상세 정보를 보여줘.', '보고서 63번의 원문 전체를 보여줘.', '오늘 점심 뭐 먹지?']
out['task_spec'] = []
for q in QS:
    s = task_spec(q)
    out['task_spec'].append({'q': q, 'required': sorted(s.required) if s else None})
out['args_schema'] = []
for a in ({'keyword': 'RAG', 'limit': 5}, {'keyword': 'RAG', 'limit': '5'}, {'keyword': 'RAG', 'limit': 6}, {'keyword': 'RAG', 'sql': 'SELECT 1'}):
    try: TitleSearchInput.model_validate(a); r = 'ok'
    except ValidationError as e: r = e.errors()[0]['type']
    out['args_schema'].append({'args': a, 'result': r})
sc = RequestScope(task_spec(QS[0]), None)
out['scope'] = {f'lookup_status {i}': sc.allows('lookup_status', {'report_id': i}) for i in (63, 64)}
out['scope']['rag_search'] = sc.allows('rag_search', {'query': 'x'})

db = sqlite3.connect(':memory:')
db.executescript("""CREATE TABLE report_categories(category_id int, code text);
CREATE TABLE reports(report_id int, category_id int);
INSERT INTO report_categories VALUES (1,'RESEARCH_PLAN'),(2,'MEETING'),(3,'EXPERIMENT');
INSERT INTO reports VALUES (1,1),(2,1),(3,1),(4,3),(5,3);""")
out['count_join'] = db.execute('''SELECT c.code, COUNT(*), COUNT(r.report_id) FROM report_categories c
 LEFT JOIN reports r ON r.category_id = c.category_id GROUP BY c.code ORDER BY c.code''').fetchall()

class Model(GenericFakeChatModel):
    def bind_tools(self, tools, **kw):
        Model.bound = [t.name for t in tools]
        return self
def call(n, args, i): return {'name': n, 'args': args, 'id': i, 'type': 'tool_call'}
def ai(*calls): return AIMessage(content='', tool_calls=list(calls))
def final(st='completed'): return AIMessage(content=json.dumps({'status': st, 'answer': '완료', 'source_ids': []}, ensure_ascii=False))
class EmptyRepo(Repo):
    def search_by_title(self, keyword, category, limit): return {'status': 'not_found', 'keyword': keyword, 'rows': []}
def settings(**k): return SimpleNamespace(**{**dict(max_model_calls=14, max_tool_calls=4, retrieve_k=8, context_k=3), **k})
def run(name, q, msgs, repo=None, st=None):
    st, repo = st or settings(), repo or Repo()
    m = Meter(st)
    try:
        r = AgentService(st, repo, None, model_factory=lambda: Model(messages=iter(msgs))).ask('req-001', SimpleNamespace(question=q, category_code=None), m)
        res = {k: r[k] for k in ('status', 'answer', 'tool_trace', 'validation')}
    except ServiceError as e:
        res = {'error': e.code, 'reason': e.reason}
    out[name] = {'q': q, **res, 'tool_calls': m.tool_calls, 'model_calls': m.model_calls, 'repo_calls': repo.calls}
T = lambda i='c1': call('search_by_title', {'keyword': 'RAG'}, i)
DT = lambda rid, i: call('get_report_detail', {'report_id': rid}, i)
run('single', QS[0], [ai(call('lookup_status', {'report_id': 63}, 'c1')), final()])
run('count', QS[4], [ai(call('count_reports_by_category', {}, 'c1')), final()])
run('sequential', QS[3], [ai(T()), ai(DT(63, 'c2')), final()])
run('same_batch', QS[3], [ai(T(), DT(63, 'c2')), final()])
run('same_batch_retry', QS[3], [ai(T(), DT(63, 'c2')), ai(DT(63, 'c3')), final()])
run('wrong_id_retry', QS[0], [ai(call('lookup_status', {'report_id': 64}, 'c1')), ai(call('lookup_status', {'report_id': 63}, 'c2')), final()])
run('claims_only', QS[0], [final()])
run('title_empty', QS[3], [ai(T()), final('insufficient_evidence')], EmptyRepo())
run('tool_limit', QS[0], [ai(call('lookup_status', {'report_id': 63}, f'c{i}')) for i in range(1, 7)] + [final()])
run('unsupported', QS[6], [final()])
out['bound_tools'] = Model.bound
Path(__file__).with_name('result.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(json.dumps(out, ensure_ascii=False, indent=1))
