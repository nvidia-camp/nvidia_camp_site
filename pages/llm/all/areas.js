/* ── 영역 그림 ──
   boxes: 이름 = [제목, 그림, 개념 한 줄, 색]   layout(m): 컴퓨터 / 휴대폰(m) 자리
   p: 선(조각이 지나는 길)   tap: 점선   ghost: 조각만 지나고 선은 그리지 않는 길
   gates: 다른 영역으로 가는 가장자리   steps: go(조각, 길) = 흐르기, work(상자, 문장, 옵션) = 그 상자가 일하기 */
const grid = (m, y, xs = [120, 310]) => i => m ? [xs[i % 2], y + Math.floor(i / 2) * 134] : null;
const FRAME4 = [290, 530, 770, 1010];
const SCENES = {
  "api-db": {
    still: "요청이 검사를 거쳐 DB에 저장되고, 결과가 응답으로 돌아옵니다",
    aria: "API·DB 그림. HTTP 요청이 Router와 검증을 지나 Session에서 SQL로 바뀌어 PostgreSQL에 저장되고, 결과 행이 다시 객체로 바뀌어 HTTP 응답으로 나갑니다. 검증에 실패하면 DB까지 가지 않고 오류 응답이 나갑니다. Agent와 RAG도 같은 DB를 씁니다.",
    boxes: {
      request: ["HTTP 요청", "request", "어떤 주소에 무엇을 할지(Method)와 보낼 내용(Body)을 담아 서버에 보냅니다.", "--d3"],
      router: ["Router", "router", "주소와 Method를 보고 맞는 함수로 연결합니다."],
      validate: ["요청 검증", "validate", "들어온 값의 모양을 Schema와 비교합니다. 맞지 않으면 DB까지 가지 않고 바로 돌려보냅니다."],
      orm: ["Session · ORM", "orm", "Python 객체와 테이블의 행을 서로 바꿔 줍니다. 요청 하나가 쓰는 작업 공간입니다."],
      tables: ["PostgreSQL", "tables", "데이터를 테이블로 나눠 저장합니다. 한 테이블이 다른 테이블의 번호(FK)를 가리켜 서로 이어집니다."],
      response: ["HTTP 응답", "response", "잘 됐는지 상태 코드로 알리고, 결과를 JSON으로 돌려줍니다."],
      join: ["JOIN", "join", "나눠 저장한 두 테이블을 같은 번호끼리 붙여 한 번에 봅니다.", "--d5"],
      constraint: ["제약조건", "constraint", "규칙에 어긋난 값은 DB가 받지 않습니다. 이미 있던 데이터는 그대로 남습니다.", "--d5"],
      transaction: ["트랜잭션", "transaction", "여러 작업을 하나로 묶어, 모두 확정(COMMIT)하거나 모두 취소(ROLLBACK)합니다.", "--d5"],
      migration: ["Migration", "migration", "데이터를 둔 채로 테이블 구조를 바꾸고, 바꾼 순서를 기록으로 남깁니다.", "--d5"]
    },
    layout: m => { const f = grid(m, 662); return m ? { W: 430, H: 880, w: 126, h: 118,
        n: { request: [73, 92], router: [215, 92], validate: [357, 92], response: [73, 262], orm: [286, 262, 268, 118], tables: [286, 440, 268, 150], join: f(0), constraint: f(1), transaction: f(2), migration: f(3) },
        heads: [[10, 20, "요청이 지나는 길"]], frames: [[4, 562, 422, 306, "DB 안에서 하는 일", 14, 588]],
        gates: { agent: [73, 396, 126, 72], rag: [73, 484, 126, 72] },
        p: { a: ["request", "router"], b: ["router", "validate"], c: ["validate", [357, 262]], d: [[357, 262], [357, 440]], e: [[215, 440], [215, 262]], f: [[215, 262], "response"], ag: [[73, 396], [215, 396]], rg: [[73, 484], [215, 484]] },
        bad: [[357, 92], [357, 177], [73, 177], [73, 262]], tap: [[[286, 440], [286, 562]]] }
      : { W: 1240, H: 590, w: 152, h: 128,
        n: { request: [84, 100], router: [266, 100], validate: [448, 100], response: [84, 288], orm: [636, 194, 158, 316], tables: [872, 194, 238, 316], join: [FRAME4[0], 500], constraint: [FRAME4[1], 500], transaction: [FRAME4[2], 500], migration: [FRAME4[3], 500] },
        heads: [[8, 22, "요청이 지나는 길"], [8, 210, "결과가 돌아오는 길"]], frames: [[190, 400, 920, 180, "DB 안에서 하는 일", 214, 425]],
        gates: { agent: [1148, 100, 152, 128], rag: [1148, 288, 152, 128] },
        p: { a: ["request", "router"], b: ["router", "validate"], c: ["validate", [636, 100]], d: [[636, 100], [872, 100]], e: [[872, 288], [636, 288]], f: [[636, 288], "response"], ag: [[1148, 100], [872, 100]], rg: [[1148, 288], [872, 288]] },
        bad: [[448, 100], [448, 262], [84, 262]], tap: [[[872, 194], [872, 400]]] }; },
    twin: { orm: { b: { back: 1 } } }, big: ["tables"],
    gates: { agent: { to: "agent", title: "Agent", text: ["상태를 조회한다"] }, rag: { to: "rag", title: "RAG", text: ["벡터를 찾는다"] } },
    steps(go, work) {
      go("요청", "a", { q: 1 }); work("router", "주소와 Method에 맞는 함수로 보냅니다"); go("요청", "b", { q: 1 }); work("validate", "값의 모양이 맞는지 검사합니다"); go("객체", "c", { q: 1 }); work("orm", "객체를 SQL로 바꿔 보냅니다"); go("SQL", "d"); work("tables", "두 테이블에 이어서 저장합니다", { s: 1.8 });
      go("행", "e"); work("orm", "저장된 행을 다시 객체로 바꿉니다", { up: "ormB" }); go("JSON", "f"); work("response", "상태 코드와 결과를 돌려줍니다");
      go("422", "bad", { bad: 1, s: 1.8, say: "검증에 실패하면 DB까지 가지 않고 돌아갑니다" });
      go("조회", "ag", { q: 1, say: "Agent도 같은 DB에서 상태를 조회합니다" }); go("벡터", "rg", { say: "RAG가 찾는 벡터도 여기에 있습니다" });
      work("join", "나눠 둔 테이블을 붙여서 봅니다"); work("constraint", "규칙에 어긋난 값은 막습니다"); work("transaction", "모두 확정하거나 모두 취소합니다"); work("migration", "테이블 구조를 바꾸고 기록합니다");
    }
  },
  llm: {
    still: "질문이 토큰이 되고, 다음 토큰을 하나씩 골라 답이 됩니다",
    aria: "LLM 그림. Agent가 보낸 질문에 Prompt와 Context를 붙여 API로 모델을 부릅니다. 모델 안에서는 Token, Embedding, Attention, 다음 토큰 고르기가 반복됩니다. 받은 답은 형식과 내용을 검사한 뒤 Agent로 돌아갑니다.",
    boxes: {
      prompt: ["Prompt", "prompt", "모델에게 할 일, 지킬 것, 원하는 답의 형식을 글로 알려 줍니다."],
      budget: ["Context", "budget", "모델이 한 번에 볼 수 있는 양은 정해져 있습니다. 이번 답에 꼭 필요한 정보만 골라 넣습니다."],
      api: ["API 호출", "api2", "외부 모델에 요청을 보내고 답을 받습니다. Streaming을 쓰면 만들어지는 대로 조금씩 받습니다."],
      token: ["Token", "token", "글을 모델이 다루는 작은 조각으로 자르고 번호를 붙입니다."],
      tokvec: ["Embedding", "tokvec", "토큰 번호마다 정해진 숫자 묶음(벡터)을 꺼냅니다. 이제 모델이 계산할 수 있습니다."],
      attention: ["Attention", "attention", "각 토큰이 앞의 어떤 토큰을 얼마나 참고할지 정해 문맥을 담습니다."],
      next: ["다음 토큰", "llm", "후보마다 확률을 매겨 하나를 고릅니다. 고른 토큰을 뒤에 붙이고 처음부터 다시 계산합니다."],
      outcheck: ["출력 검증", "outcheck", "정한 형식에 맞는지 보고, 내용이 맞는지는 따로 봅니다. 형식이 맞아도 내용은 틀릴 수 있습니다."],
      retry: ["재시도", "retry", "잠깐 막힌 오류만 점점 길게 기다렸다가 다시 보냅니다. 인증이나 권한 오류는 다시 보내도 풀리지 않아 멈춥니다.", "--d5"],
      cache: ["Response Cache", "cache", "같은 요청이 다시 오면 저장해 둔 답을 씁니다. 모델을 다시 부르지 않습니다.", "--d5"],
      routing: ["Model Routing", "routing", "요청에 맞는 모델을 부르기 전에 고릅니다.", "--d5"],
      usage: ["Token Usage", "usage", "넣은 토큰과 만든 토큰 수로 비용이 정해집니다. 호출마다 기록해 둡니다.", "--d5"]
    },
    layout: m => { const f = grid(m, 842); return m ? { W: 430, H: 1060, w: 126, h: 118,
        n: { prompt: [215, 92], budget: [357, 92], outcheck: [73, 262], api: [286, 262, 268, 118], next: [215, 448], token: [357, 448], attention: [215, 604], tokvec: [357, 604], retry: f(0), cache: f(1), routing: f(2), usage: f(3) },
        heads: [[146, 20, "모델에 부탁하기"]], frames: [[142, 346, 286, 330, "모델 안에서", 156, 372, "--d4"], [4, 742, 422, 306, "비용을 아끼고 실패를 다룰 때", 14, 768]],
        gates: { agent: [73, 92, 126, 118] },
        p: { a: [[73, 92], "prompt"], b: ["prompt", "budget"], c: ["budget", [357, 262]], d: [[357, 262], "token"], t1: ["token", "tokvec"], t2: ["tokvec", "attention"], t3: ["attention", "next"], t4: ["next", "token"], e: ["next", [215, 262]], f: [[215, 262], "outcheck"], g: ["outcheck", [73, 92]] },
        tap: [[[110, 262], [110, 742]]] }
      : { W: 1240, H: 600, w: 152, h: 128,
        n: { prompt: [266, 100], budget: [448, 100], api: [636, 194, 158, 316], outcheck: [448, 288], token: [872, 110], tokvec: [1110, 110], next: [872, 288], attention: [1110, 288], retry: [FRAME4[0], 510], cache: [FRAME4[1], 510], routing: [FRAME4[2], 510], usage: [FRAME4[3], 510] },
        heads: [[190, 22, "모델에 부탁하기"], [372, 210, "받은 답 확인하기"]], frames: [[768, 6, 464, 362, "모델 안에서", 786, 32, "--d4"], [190, 410, 920, 180, "비용을 아끼고 실패를 다룰 때", 214, 435]],
        gates: { agent: [84, 194, 152, 316] },
        p: { a: [[84, 100], "prompt"], b: ["prompt", "budget"], c: ["budget", [636, 100]], d: [[636, 110], "token"], t1: ["token", "tokvec"], t2: ["tokvec", "attention"], t3: ["attention", "next"], t4: ["next", "token"], e: ["next", [636, 288]], f: [[636, 288], "outcheck"], g: ["outcheck", [84, 288]] },
        tap: [[[636, 194], [636, 410]]] }; },
    split: { api: ["send", "stream"] },
    gates: { agent: { to: "agent", title: "Agent", top: "질문을 보내고", bottom: "답을 받는다" } },
    steps(go, work) {
      go("질문", "a", { q: 1 }); work("prompt", "할 일과 답 형식을 알려 줍니다"); go("Prompt", "b"); work("budget", "필요한 정보만 골라 넣습니다"); go("입력", "c"); work("api", "모델에 요청을 보냅니다"); go("글", "d");
      work("token", "글을 토큰으로 자릅니다"); go("번호", "t1"); work("tokvec", "토큰 번호를 벡터로 바꿉니다"); go("벡터", "t2"); work("attention", "앞의 토큰을 얼마나 볼지 정합니다"); go("문맥", "t3"); work("next", "다음 토큰 하나를 고릅니다", { s: 1.7 });
      go("+1", "t4", { q: 1, s: 1, say: "고른 토큰을 붙여 다시 돕니다" }); go("+1", "t1", { q: 1, s: .5 }); go("+1", "t2", { q: 1, s: .5 }); go("+1", "t3", { q: 1, s: .5 });
      go("토큰", "e"); work("api", "만들어지는 대로 조금씩 받습니다", { up: "apiB", s: 1.6 }); go("답", "f"); work("outcheck", "형식과 내용을 따로 확인합니다"); go("답", "g", { s: 1.2 });
      work("retry", "잠깐 막힌 것이면 기다렸다 다시 보냅니다", { s: 1.8 }); work("cache", "같은 요청이면 저장한 답을 씁니다", { s: 1.6 }); work("routing", "요청에 맞는 모델을 고릅니다"); work("usage", "토큰 수로 비용을 기록합니다");
    }
  },
  rag: {
    still: "문서와 질문이 pgvector에서 만나 근거가 됩니다",
    aria: "RAG 그림. 문서는 Parsing, Chunking, Embedding을 거쳐 pgvector에 저장됩니다. Agent가 보낸 질문은 다듬어지고 같은 모델로 벡터가 되어 pgvector에서 가까운 문서를 찾습니다. 후보는 다시 순서를 매긴 뒤 근거로 묶여 Agent로 돌아갑니다. 아래에서는 정답과 비교해 검색과 답변을 평가합니다.",
    boxes: {
      docs: ["문서", "docs", "PDF, 웹 페이지, 글 파일처럼 형식이 제각각인 원본입니다."],
      parse: ["Parsing", "parse", "파일에서 글자와 구조(제목·문단·표)를 꺼냅니다."],
      chunk: ["Chunking", "chunk", "긴 글을 찾기 좋은 크기로 자릅니다. 문맥이 끊기지 않게 이웃한 조각끼리 끝을 조금 겹칩니다."],
      embed: ["Embedding", "embed", "글의 뜻을 숫자 묶음(벡터)으로 바꿉니다. 문서와 질문을 같은 모델로 바꿔야 서로 비교할 수 있습니다."],
      store: ["pgvector", "store", "벡터를 저장해 두는 곳입니다. 뜻이 비슷한 글은 가까이 모여 있어서, 질문 근처를 보면 관련 문서가 나옵니다."],
      rewrite: ["Query Rewrite", "rewrite", "앞 대화를 알아야 통하는 질문을, 그 문장만 봐도 뜻이 통하는 질문으로 바꿉니다.", "--d3"],
      search: ["Retrieval", "search", "질문과 가까운 순서대로 후보를 넉넉히 가져옵니다."],
      rerank: ["Reranking", "rerank", "질문과 후보를 한 쌍씩 함께 읽고 순서를 다시 매겨, 정말 맞는 것만 위로 올립니다."],
      context: ["Context", "context", "고른 근거에 번호와 출처를 붙여 질문과 함께 묶습니다. LLM은 이 묶음을 보고 답합니다."],
      gold: ["Gold Dataset", "gold", "질문마다 찾아야 할 정답 문서를 사람이 미리 정해 둔 시험지입니다.", "--d5"],
      evalSearch: ["검색 평가", "evalSearch", "정답 문서를 빠뜨리지 않았는지, 위쪽에 잘 올렸는지 봅니다.", "--d5"],
      evalAnswer: ["답변 평가", "evalAnswer", "답의 문장마다 근거가 있는지 봅니다. 근거 없는 문장은 지어낸 말일 수 있습니다.", "--d5"]
    },
    layout: m => m ? { W: 430, H: 910, w: 126, h: 118,
        n: { docs: [73, 92], parse: [215, 92], chunk: [357, 92], rewrite: [215, 262], embed: [357, 262], store: [286, 440, 268, 172], search: [357, 622], rerank: [215, 622], context: [73, 622], evalAnswer: [73, 830], gold: [215, 830], evalSearch: [357, 830] },
        heads: [[10, 20, "문서를 넣을 때"], [10, 190, "질문이 올 때"]], frames: [[4, 732, 422, 170, "잘 찾고, 잘 답했는지 볼 때", 14, 758]],
        gates: { agent: [73, 262, 126, 118] },
        p: { a: ["docs", "parse"], b: ["parse", "chunk"], c: ["chunk", "embed"], d: ["embed", [357, 440]], q1: [[73, 262], "rewrite"], q2: ["rewrite", "embed"], s: [[357, 440], "search"], r: ["search", "rerank"], x: ["rerank", "context"], back: ["context", [73, 262]] }, ghost: { d2: ["embed", [357, 440]] },
        tap: [[[357, 622], [357, 830]], [[73, 262], [18, 262], [18, 715], [73, 715], [73, 830]], [[215, 830], [357, 830]], [[215, 830], [73, 830]]] }
      : { W: 1240, H: 742, w: 152, h: 128,
        n: { docs: [84, 100], parse: [266, 100], chunk: [448, 100], rewrite: [266, 288], embed: [636, 194, 158, 316], store: [872, 194, 238, 316], search: [1148, 100], rerank: [1148, 288], context: [636, 456], evalAnswer: [448, 652], gold: [800, 652], evalSearch: [1148, 652] },
        heads: [[8, 22, "문서를 넣을 때"], [190, 210, "질문이 올 때"]], frames: [[352, 552, 882, 180, "잘 찾고, 잘 답했는지 볼 때", 540, 576]],
        gates: { agent: [84, 372, 152, 296] },
        p: { a: ["docs", "parse"], b: ["parse", "chunk"], c: ["chunk", [636, 100]], d: [[636, 100], [872, 100]], q1: [[84, 288], "rewrite"], q2: ["rewrite", [636, 288]], d2: [[636, 288], [872, 288]], s: [[872, 100], "search"], r: ["search", "rerank"], x: ["rerank", [1148, 456], "context"], back: ["context", [84, 456]] },
        tap: [[[1148, 456], [1148, 652]], [[84, 456], [84, 652], [448, 652]], [[800, 652], [1148, 652]], [[800, 652], [448, 652]]] },
    twin: { embed: { b: { ask: 1 }, label: "같은 모델로", one: 1 } }, big: ["store"],
    gates: { agent: { to: "agent", title: "Agent", top: "질문을 보내고", bottom: "근거를 받는다" } },
    steps(go, work) {
      go("doc", "a"); work("parse", "파일에서 글자를 꺼냅니다"); go("text", "b"); work("chunk", "찾기 좋은 크기로 자릅니다"); go("chunk", "c"); work("embed", "조각의 뜻을 벡터로 바꿉니다"); go("vec", "d"); work("store", "뜻이 비슷한 것끼리 가까이 저장됩니다", { s: 1.5, mode: "add" });
      go("ask", "q1"); work("rewrite", "질문을 혼자서도 뜻이 통하게 다듬습니다", { s: 1.6 }); go("ask", "q2", { s: 1.1 }); work("embed", "질문도 같은 모델로 벡터가 됩니다", { up: "embedB" }); go("askvec", "d2"); work("store", "질문과 가까운 문서를 찾습니다", { s: 2 });
      go("cards", "s"); work("search", "가까운 순서로 후보를 가져옵니다"); go("cards", "r", { s: .7 }); work("rerank", "정말 맞는 것을 위로 올립니다", { s: 1.6 }); go("proof", "x", { s: 1.3 }); work("context", "근거에 출처를 붙여 묶습니다"); go("proof", "back", { s: 1.3 });
      work("gold", "미리 정해 둔 정답을 꺼냅니다"); work("evalSearch", "정답 문서를 찾았는지 봅니다", { s: 1.6 }); work("evalAnswer", "답이 근거에서 나왔는지 봅니다", { s: 1.8 });
    }
  },
  agent: {
    still: "LLM이 도구를 고르고 결과를 보며, 답할 수 있을 때까지 반복합니다",
    aria: "Agent 그림. 질문이 대화 기록에 쌓이고 LLM이 다음 행동을 판단합니다. 도구가 필요하면 Tool Call을 만들고, 서버가 실행해 결과를 돌려줍니다. 결과를 본 LLM이 다시 판단하고, 충분하면 최종 답변을 냅니다.",
    boxes: {
      history: ["대화 기록", "history", "질문, 도구 요청, 도구 결과가 차례로 쌓입니다. LLM은 이 기록을 보고 판단합니다."],
      judge: ["LLM의 판단", "judge", "기록과 쓸 수 있는 도구를 보고 다음 행동을 고릅니다. 도구가 더 필요한지, 이제 답해도 되는지 정합니다."],
      toolcall: ["Tool Call", "toolcall", "쓸 도구의 이름과 입력을 적은 요청서입니다. LLM은 요청만 하고 직접 실행하지 않습니다."],
      exec: ["Tool 실행", "exec", "서버가 요청을 검사한 뒤 도구를 실행합니다."],
      toolmsg: ["Tool 결과", "toolmsg", "어느 요청의 결과인지 번호로 짝지어 LLM에게 돌려줍니다."],
      answer: ["최종 답변", "answer", "더 부를 도구가 없으면 모은 결과로 답합니다. 출처가 맞는지는 서버가 확인합니다."],
      schema: ["Tool Schema", "schema", "도구의 이름, 쓰임새, 입력을 적은 설명서입니다. LLM은 이것을 보고 도구를 고릅니다.", "--d5"],
      argcheck: ["입력 검사", "argcheck", "LLM이 만든 입력도 그대로 믿지 않습니다. 형식에 맞지 않으면 도구를 실행하지 않습니다.", "--d5"],
      limit: ["횟수 제한", "limit", "도구를 부르는 횟수를 정해 두어 끝없이 반복하지 않게 합니다.", "--d5"],
      perm: ["권한", "perm", "무엇까지 할 수 있는지는 서버가 정합니다. 조회용 도구는 읽기만 할 수 있습니다.", "--d5"]
    },
    layout: m => { const f = grid(m, 932); return m ? { W: 430, H: 1150, w: 126, h: 118,
        n: { history: [215, 92], answer: [73, 262], judge: [286, 262, 268, 132], toolmsg: [215, 440], toolcall: [357, 440], exec: [286, 606, 268, 118], schema: f(0), argcheck: f(1), limit: f(2), perm: f(3) },
        heads: [[146, 20, "판단하고 실행하기를 반복"]], frames: [[4, 832, 422, 306, "마음 놓고 맡기려면", 14, 858]],
        gates: { api: [73, 92, 126, 118], llm: [357, 92, 126, 118], rag: [215, 744, 126, 84], db: [357, 744, 126, 84] },
        p: { a: [[73, 92], "history"], b: ["history", [215, 262]], l: [[357, 262], [357, 92]], c: [[357, 262], "toolcall"], d: ["toolcall", [357, 606]], r: [[215, 606], [215, 744]], s: [[357, 606], [357, 744]], e: [[215, 606], "toolmsg"], f: ["toolmsg", [215, 262]], g: [[215, 262], "answer"], h: ["answer", [73, 92]] },
        tap: [[[152, 606], [110, 606], [110, 832]]] }
      : { W: 1240, H: 700, w: 152, h: 128,
        n: { history: [270, 100], answer: [270, 288], judge: [494, 194, 210, 316], toolcall: [718, 100], toolmsg: [718, 288], exec: [930, 194, 152, 316], schema: [FRAME4[0], 610], argcheck: [FRAME4[1], 610], limit: [FRAME4[2], 610], perm: [FRAME4[3], 610] },
        heads: [[642, 22, "도구가 더 필요하면"], [194, 210, "충분하면"]], frames: [[190, 510, 920, 180, "마음 놓고 맡기려면", 214, 535]],
        gates: { api: [84, 194, 152, 316], llm: [494, 436, 210, 84], rag: [1148, 100, 152, 128], db: [1148, 288, 152, 128] },
        p: { a: [[84, 100], "history"], b: ["history", [494, 100]], l: [[494, 288], [494, 436]], c: [[494, 100], "toolcall"], d: ["toolcall", [930, 100]], r: [[930, 100], [1148, 100]], s: [[930, 288], [1148, 288]], e: [[930, 288], "toolmsg"], f: ["toolmsg", [494, 288]], g: [[494, 288], "answer"], h: ["answer", [84, 288]] },
        tap: [[[930, 194], [930, 510]]] }; },
    big: ["judge", "exec"],
    gates: { api: { to: "api-db", title: "API", top: "질문이 들어오고", bottom: "답이 나간다" }, llm: { to: "llm", title: "LLM", text: ["판단은 LLM이 한다"], small: 1 }, rag: { to: "rag", title: "RAG", text: ["문서를 찾는다"], small: 1 }, db: { to: "api-db", title: "DB", text: ["상태를 조회한다"], small: 1 } },
    steps(go, work) {
      const round = (mode, tok, path, res, say) => { go("요청", "c"); work("toolcall", "쓸 도구와 입력을 적습니다", { mode, s: 1.2 }); go("요청", "d", { s: .7 }); work("exec", say, { mode, s: 1.2 }); go(tok, path, { s: .7 }); go(res, path, { s: .7, back: 1 }); go("결과", "e", { s: .7 }); work("toolmsg", "결과를 요청과 짝지어 돌려줍니다", { s: 1.2 }); go("결과", "f", { s: .7 }); };
      go("질문", "a", { q: 1 }); work("history", "질문이 기록에 쌓입니다"); go("기록", "b"); work("judge", "문서에서 찾아야겠다고 판단합니다", { mode: 0, s: 1.6 });
      round(0, "찾기", "r", "근거", "서버가 문서 검색을 실행합니다"); work("judge", "결과를 보고, 상태도 필요하다고 판단합니다", { mode: 1, s: 1.6 });
      round(1, "조회", "s", "행", "서버가 DB 조회를 실행합니다"); work("judge", "이제 답할 수 있다고 판단합니다", { mode: 2, s: 1.6 });
      go("답", "g"); work("answer", "모은 결과로 답합니다"); go("답", "h");
      work("schema", "도구 설명서를 보고 고릅니다"); work("argcheck", "LLM이 만든 입력도 검사합니다", { s: 1.6 }); work("limit", "정한 횟수까지만 부릅니다", { s: 1.6 }); work("perm", "할 수 있는 일을 서버가 정합니다");
    }
  }
};

/* 흐르는 조각의 모양. 여기 없는 이름은 글자가 적힌 알약이 된다 */
const PIECES = {
  doc(g) { sheet(g, 26, 32, "pg f"); T(g, 0, 6, "PDF", "b"); },
  text(g) { R(g, -16, -13, 32, 26, "card", 4); [-7, 0, 7].forEach((v, i) => R(g, -11, v - 1.5, [22, 16, 20][i], 3, "k2", 1.5)); },
  chunk(g) { [-14, 0, 14].forEach(v => { R(g, v - 6, -11, 12, 22, "card", 3); R(g, v - 2, -7, 4, 14, "k2", 1); }); },
  vec(g) { R(g, -27, -15, 54, 30, "card", 6); bars(g, -23.5, "k2", VEC.map(v => v * .7)).forEach(f => f(1)); },
  ask(g) { el("circle", { r: 14, class: "askdot" }, g); T(g, 0, 6, "?", "qs big"); },
  askvec(g) { R(g, -27, -15, 54, 30, "card askc", 6); bars(g, -23.5, "ask", VEC.map(v => v * .7)).forEach(f => f(1)); },
  cards(g) { [-6, 0, 6].forEach(v => R(g, -14 + v, -10 - v, 28, 18, "card", 3)); },
  proof(g) { R(g, -18, -13, 36, 26, "card best", 5); T(g, 0, 5, "근거", "b"); }
};

function scene(id) {
  const S = SCENES[id], A = AREAS.find(a => a.id === id), m = narrow.matches, L = S.layout(m);
  const at = v => typeof v === "string" ? L.n[v].slice(0, 2) : v, P = {};
  for (const [k, p] of Object.entries({ ...L.p, ...L.ghost })) P[k] = p.map(at);
  if (L.bad) P.bad = L.bad;
  const svg = el("svg", { viewBox: `0 0 ${L.W} ${L.H}`, role: "group", "aria-label": S.aria });
  L.frames.forEach(([x, y, width, height, s, tx, ty, c = "--d5"]) => { el("rect", { x, y, width, height, rx: 16, class: "evalf" + (c === "--d5" ? "" : " solid"), style: `--f: var(${c})` }, svg); });
  L.tap.forEach(p => el("path", { class: "tapl", d: line(p) }, svg));
  if (L.bad) el("path", { class: "tapl badl", d: line(L.bad) }, svg);
  for (const k in L.p) pipe(svg, P[k]);
  L.frames.forEach(([, , , , s, x, y]) => el("text", { x, y, class: "rowname" }, svg, s));
  L.heads.forEach(([x, y, s]) => el("text", { x, y, class: "rowname" }, svg, s));
  const toks = grp(svg), up = {}, box = {};
  for (const k in S.boxes) {
    const [x, y, w = L.w, h = L.h] = L.n[k], [name, viz, txt, c = A.c] = S.boxes[k];
    const g = box[k] = el("g", { class: "box", role: "button", tabindex: 0, "aria-haspopup": "dialog", "aria-label": `${name}. ${txt}`, style: `--c: var(${c})` }, svg);
    el("rect", { class: "node", x: x - w / 2, y: y - h / 2, width: w, height: h, rx: 14 }, g);
    el("text", { class: "t" + (m ? " sm" : ""), x, y: y - h / 2 + 23, "text-anchor": "middle" }, g, name);
    const add = (dx, dy, v, o, k = m ? .9 : 1) => { const q = grp(g); q.setAttribute("transform", `translate(${x + dx} ${y + dy}) scale(${k})`); return VIZ[v](q, o); };
    const tw = S.twin?.[k], sp = S.split?.[k];
    if (S.big?.includes(k)) up[k] = add(0, 12, viz, { w: w - 34, h: h - 62, r: m ? 5 : 6 }, 1);
    else if ((tw || sp) && !(m && tw?.one)) {
      const [a, b] = m ? [[-65, 12], [65, 12]] : [[0, h / -2 + 80], [0, h / 2 - 66]];
      up[k] = add(...a, sp ? sp[0] : viz); up[k + "B"] = add(...b, sp ? sp[1] : viz, tw?.b);
      if (tw?.label && !m) el("text", { class: "s", x, y: y + 12, "text-anchor": "middle" }, g, tw.label);
    } else up[k] = add(0, 12, viz);
    if ((tw || sp) && !up[k + "B"]) up[k + "B"] = up[k];
    const see = el("g", { class: "see", transform: `translate(${x + w / 2 - 3} ${y - h / 2 + 3})` }, g);
    el("circle", { r: 9 }, see); el("path", { d: "M-3.5 0 H3.5 M0 -3.5 V3.5" }, see);
    const open = () => openPop(A.name, name, txt, viz, c);
    g.addEventListener("click", open);
    g.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); open(); } });
  }
  /* 가장자리: 선이 들어오고 나가는 곳. 여기만 다른 영역으로 간다 */
  for (const k in S.gates) {
    const [x, y, w, h] = L.gates[k], G = S.gates[k], to = AREAS.find(a => a.id === G.to), tall = h > 200, low = h < 100;
    const say = G.text || [G.top, G.bottom], a = el("a", { href: `../${G.to}/`, class: "gate", style: `--c: var(${to.c})`, "aria-label": `${to.name} 영역으로 이동. ${say.join(" ")}` }, svg);
    el("rect", { class: "node", x: x - w / 2, y: y - h / 2, width: w, height: h, rx: 14 }, a);
    const txt = (s, dy, cls = "s") => el("text", { class: cls, x, y: y + dy, "text-anchor": "middle" }, a, s);
    let by;
    if (tall) { txt(G.title, -28, "t"); txt(G.top, -h / 2 + 68); txt(G.bottom, h / 2 - 60); by = 8; }
    else if (low) { txt(say[0], -11); by = 18; }
    else { const top = -34 + (say.length < 2 ? 6 : 0); txt(G.title, top, "t" + (m ? " sm" : "")); say.forEach((s, i) => txt(s, top + 22 + i * 18)); by = say.length < 2 ? 26 : 34; }
    R(a, x - 54, y + by - 14, 108, 28, "gobtn", 14); txt(`${to.name} 영역 ›`, by + 4.5, "gotxt");
  }
  host.replaceChildren(svg);

  const tok = {}, TL = []; let c = 0;
  const piece = (k, o) => tok[k + (o.bad ? "!" : o.q ? "?" : "")] ||= (() => {
    const g = el("g", { style: `--c: var(${o.bad ? "--warn" : o.q ? "--d3" : A.c})` }, toks); g.style.opacity = 0;
    if (PIECES[k]) PIECES[k](g); else { const w = Math.max(38, [...k].reduce((n, ch) => n + (ch > "~" ? 13 : 8), 18)); R(g, -w / 2, -14, w, 28, "chip", 14); T(g, 0, 4.5, k, "chipt"); }
    return g;
  })();
  const go = (k, p, o = {}) => { TL.push({ a: c, b: c += o.s || .85, tok: piece(k, o), path: o.back ? [...P[p]].reverse() : P[p], say: o.say }); };
  const work = (b, say, o = {}) => { TL.push({ a: c, b: c += o.s || 1.4, box: b, up: up[o.up || b], say, mode: o.mode }); };
  S.steps(go, work); c += .8;
  Object.values(up).forEach(f => f(1));
  const say = document.querySelector(".say");
  let was = null;
  const frame = s => {
    const e = TL.find(e => s >= e.a && s < e.b);
    if (was && was !== e) { if (was.box) { was.up(1, was.mode === "add" ? undefined : was.mode); box[was.box].classList.remove("hot"); } else was.tok.style.opacity = 0; }
    was = e; if (!e) return;
    const k = (s - e.a) / (e.b - e.a);
    if (e.say) say.textContent = e.say;
    if (e.box) { e.up(Math.min(1, k / .8), e.mode); box[e.box].classList.add("hot"); }
    else { const [px, py] = along(e.path, ez(k)); put(e.tok, px, py, 1); }
  };
  window.sceneSeek = frame; window.sceneTL = TL;   // 장면 확인용
  if (still) { say.textContent = S.still; return; }
  play(c, frame);
}
