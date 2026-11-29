# Day31 페이지 실측: 실습 01_basic mentor 코드를 그대로 import해 DB·GPU·LLM 없이 실행한다.
# 검색(E5·pgvector)·재정렬(Cross-Encoder)·LLM은 Stub으로 주입(DI)하고, 그 밖의 경로는 원본 코드다.
# 실행: uv run --no-project --with fastapi --with httpx --with sqlalchemy --with pydantic \
#        --with python-dotenv --with langchain --with langchain-core --with langchain-openai python run.py
import json, sys, importlib.metadata as md
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[5] / '05_LLM_RAG/20261130/mentor/01_basic/report-agent-service'
sys.path.insert(0, str(PROJECT))

from fastapi.testclient import TestClient
from langchain_core.documents import Document
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.runnables import RunnableLambda
from app.main import create_app
from app.core.settings import Settings
from app.rag.ids import explicit_ids
from app.rag.documents import to_document, source_of
from app.rag.pipeline import RagPipeline, RAG_PROMPT
from app.services.rag_service import RagService
from app.services.errors import ServiceError, ERRORS

out = {'env': {'python': sys.version.split()[0],
               **{p: md.version(p) for p in ('fastapi', 'pydantic', 'langchain-core')}},
       'note': '보고서 행·점수는 교육용 고정값. DB·E5·Cross-Encoder·LLM은 Stub'}

# 교육용 보고서 행 (강의 응답 예시의 63번 제목 사용)
ROWS = [
    {'report_id': 63, 'title': 'RAG 근거 인용 정확도 향상 계획', 'category_code': 'RESEARCH_PLAN', 'revision': 1,
     'overview': '출처 인용 정확도 개선 계획', 'distance': 0.182, 'content': '가' * 3500},
    {'report_id': 71, 'title': 'Reranker 도입 실험', 'category_code': 'EXPERIMENT', 'revision': 2,
     'overview': 'Cross-Encoder 재정렬 실험', 'distance': 0.205, 'content': '나' * 2500},
    {'report_id': 88, 'title': '검색 품질 점검 회의록', 'category_code': 'MEETING', 'revision': 1,
     'overview': '검색 품질 점검 회의', 'distance': 0.231, 'content': '다' * 2500},
]

# 4교시: SQL Row → Document
doc = to_document(ROWS[0])
out['document'] = {'page_content_len': len(doc.page_content), 'metadata_keys': list(doc.metadata), 'source_of': source_of(doc)}

# 4교시: 명시 ID 추출
ids = {}
for q in ['보고서 63번의 핵심 내용을 알려줘.', 'RPT-63과 RPT-71을 비교해줘', 'report id 63 요약', 'RAG 인용 개선 계획을 알려줘', '보고서 99999999999999999999']:
    try:
        ids[q] = sorted(explicit_ids(q))
    except ServiceError as e:
        ids[q] = f'{e.code} ({e.http_status}) · {e.reason}'
out['explicit_ids'] = ids

# 5교시: Context Builder (context_k=3, 글자 예산 9000 vs 4000)
settings = Settings('', '', 'fixture-model')
docs = [to_document(r) for r in ROWS]
ctx = {}
for chars in (9000, 4000):
    s = Settings('', '', 'fixture-model', context_chars=chars)
    p = RagPipeline(s, None, None, None)
    text, sources = p.build_context(docs, 3)
    items = json.loads(text)
    ctx[str(chars)] = {'included': [x['source_id'] for x in sources], 'content_len': [len(x['content']) for x in items], 'json_len': len(text)}
out['context'] = ctx

# 6교시: Prompt Message 구성, LCEL 선언과 invoke
pv = RAG_PROMPT.invoke({'question': '보고서 63번의 핵심 내용을 알려줘.', 'query': '보고서 63번의 핵심 내용을 알려줘.', 'context': '[...]'})
out['prompt_messages'] = [{'type': m.type, 'head': m.content[:40]} for m in pv.to_messages()]
from langchain_core.callbacks import BaseCallbackHandler
class CountCalls(BaseCallbackHandler):  # Chat Model이 실제로 실행될 때마다 1 증가
    n = 0
    def on_chat_model_start(self, *args, **kwargs): CountCalls.n += 1
fake = FakeListChatModel(responses=['{"status":"completed","answer":"인용 정확도 개선 계획입니다. [RPT-63]","source_ids":["RPT-63"]}'],
                         callbacks=[CountCalls()])
chain = RunnableLambda(lambda d: {k: d[k] for k in ('question', 'query', 'context')}) | RAG_PROMPT | fake
out['lcel'] = {'chain_type': type(chain).__name__, 'calls_after_declare': CountCalls.n}
msg = chain.invoke({'question': 'q', 'query': 'q', 'context': '[]', 'sources': []})
out['lcel'].update({'invoke_result_type': type(msg).__name__, 'calls_after_invoke': CountCalls.n, 'content': msg.content})


# 3·7교시: Runtime에 Stub을 주입(DI)해 FastAPI → RagService → RagPipeline 전체 경로 실행
class StubRetriever:
    def __init__(self, rows): self.rows = rows
    def search(self, q, category_code, top_k, meter, ids):
        rows = [r for r in self.rows if (not ids or r['report_id'] in ids)]
        return [to_document(r) for r in rows][:top_k]

class StubReranker:  # 같은 후보의 순서만 바꾼다 (교육용 점수)
    SCORES = {63: 0.91, 71: 0.47, 88: 0.12}
    def rank(self, query, docs, meter):
        for d in docs: d.metadata['reranker_score'] = self.SCORES[d.metadata['report_id']]
        return sorted(docs, key=lambda d: -d.metadata['reranker_score'])

def make_runtime(rows, answer):
    calls = {'model': 0}
    def factory():
        calls['model'] += 1
        return FakeListChatModel(responses=[answer])
    pipe = RagPipeline(settings, StubRetriever(rows), StubReranker(), factory)
    class Runtime:
        def __init__(self):
            self.settings = settings
            self.rag_service = RagService(settings, pipe)
        def health(self): return {'mode': 'fixture'}
        def close(self): pass
    return Runtime, calls

GOOD = '{"status":"completed","answer":"인용 정확도 개선 계획입니다. [RPT-63]","source_ids":["RPT-63"]}'
FAKE = '{"status":"completed","answer":"근거는 [RPT-999]입니다.","source_ids":["RPT-999"]}'
cases = {
    'completed': (ROWS, GOOD, {'question': '보고서 63번의 핵심 내용을 알려줘.', 'category_code': None}),
    'no_candidates': ([], GOOD, {'question': '보고서 63번의 핵심 내용을 알려줘.', 'category_code': None}),
    'fake_citation': (ROWS, FAKE, {'question': 'RAG 인용 개선 계획을 알려줘', 'category_code': None}),
    'blank_question': (ROWS, GOOD, {'question': '     '}),
    'extra_field': (ROWS, GOOD, {'question': '보고서 63번의 핵심 내용을 알려줘.', 'k': 10}),
    'wrong_category': (ROWS, GOOD, {'question': '보고서 63번의 핵심 내용을 알려줘.', 'category_code': 'WRONG'}),
}
http = {}
for name, (rows, answer, body) in cases.items():
    Runtime, calls = make_runtime(rows, answer)
    with TestClient(create_app(Runtime), raise_server_exceptions=False) as c:
        r = c.post('/api/v1/rag/ask', json=body)
        j = r.json()
        if 'request_id' in j: j['request_id'] = '<uuid4>'
        if 'latency_ms' in j: j['latency_ms'] = '<측정값>'
        http[name] = {'status_code': r.status_code, 'body': j, 'model_calls': calls['model']}
Runtime, _ = make_runtime(ROWS, GOOD)
with TestClient(create_app(Runtime), raise_server_exceptions=False) as c:
    http['get_method'] = {'status_code': c.get('/api/v1/rag/ask').status_code, 'body': c.get('/api/v1/rag/ask').json()}
    http['unknown_path'] = {'status_code': c.get('/api/v1/unknown').status_code, 'body': c.get('/api/v1/unknown').json()}
out['http'] = http

# 8교시: 오류 코드 → HTTP 상태 (원본 errors.py)
out['errors'] = {k: v[0] for k, v in ERRORS.items() if k in
                 ('VALIDATION_ERROR', 'OUTPUT_CONTRACT_ERROR', 'DB_UNAVAILABLE', 'GPU_UNAVAILABLE',
                  'EMBEDDING_UNAVAILABLE', 'RERANKER_UNAVAILABLE', 'LLM_UNAVAILABLE', 'LLM_TIMEOUT')}

dst = Path(__file__).with_name('result.json')
dst.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps(out, ensure_ascii=False, indent=1))
