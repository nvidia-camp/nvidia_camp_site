/* ── 상자 안 그림: 가운데가 (0,0), 대략 ±62 × ±38. 돌려주는 함수에 진행도 t(0~1)를 넣으면 그 순간을 그린다. t=1이 평소 모습 ── */
const cl = x => Math.max(0, Math.min(1, x)), ez = x => { x = cl(x); return x * x * (3 - 2 * x); };
const part = (t, a, b) => ez((t - a) / (b - a)), mixN = (a, b, k) => a + (b - a) * k;
const put = (e, x, y, o) => { e.setAttribute("transform", `translate(${x} ${y})`); if (o != null) e.style.opacity = o; };
const R = (p, x, y, w, h, cls, rx = 2) => el("rect", { x, y, width: w, height: h, rx, class: cls }, p);
const T = (p, x, y, s, cls = "", anchor = "middle") => el("text", { x, y, class: "v " + cls, "text-anchor": anchor }, p, s);
const D = (p, d, cls = "ln") => el("path", { d, class: cls }, p);
const grp = p => el("g", {}, p);
const VEC = [12, -7, 17, 6, -12, 14, -5];
function bars(p, x, cls, H = VEC) { return H.map((h, i) => { const b = R(p, x + i * 7, 0, 5, 1, cls, 1); return k => { b.setAttribute("height", Math.max(1, Math.abs(h) * k)); b.setAttribute("y", h > 0 ? -h * k : 0); }; }); }
function sheet(p, w = 30, h = 38, cls = "pg") { D(p, `M${-w / 2} ${-h / 2} h${w - 8} l8 8 v${h - 8} h${-w} z`, cls); }
/* 뜻이 비슷한 문서끼리 모인 자리 (0~1). 물음에 가까운 세 점은 그려진 거리로 고른다 */
const DOTS = [[.16, .2], [.25, .3], [.13, .36], [.3, .16], [.74, .18], [.85, .28], [.7, .32], [.88, .13], [.2, .76], [.3, .86], [.14, .88], [.6, .64], [.76, .6], [.72, .8], [.92, .7], [.5, .88]];
const ASK = [.67, .71];

const VIZ = {
  docs(g) {
    const s = [["PDF", -40], ["HTML", 0], ["TXT", 40]].map(([n, x]) => { const q = grp(g); sheet(q, 35, 44); [-8, -3].forEach(y => R(q, -10, y, 20, 2, "pale")); T(q, 0, 14, n, "b"); return [q, x]; });
    return t => s.forEach(([q, x], i) => put(q, x, -5 * Math.sin(Math.PI * cl(t * 1.6 - i * .3))));
  },
  parse(g) {
    const p = grp(g); put(p, -38, 0); sheet(p, 38, 52); R(p, -13, 8, 26, 12, "dim", 2); D(p, "M-10 18 l6 -6 5 4 4 -5 6 7", "ln thin");
    D(g, "M-12 0 h14 m-4 -4 l4 4 -4 4", "ar");
    const L = [[22, 5, "k2"], [26, 3, "k"], [20, 3, "k"], [26, 3, "k"]].map(([w, h, c]) => R(g, 0, 0, w, h, c, 1.5));
    return t => L.forEach((r, i) => { const k = part(t, i * .15, i * .15 + .5); r.setAttribute("x", mixN(-51, 14, k)); r.setAttribute("y", mixN(-18 + i * 6, -19 + i * 11, k)); r.setAttribute("width", [22, 26, 20, 26][i] * mixN(1, 1.5, k)); });
  },
  chunk(g) {
    const c = [0, 1, 2].map(i => { const q = grp(g); R(q, 0, -24, 37, 48, "card", 4); [0, 1, 2, 3].forEach(j => { const same = (j === 3 && i < 2) || (j === 0 && i > 0); R(q, 4 + j * 8, -17, 5, 34, same ? "hot2" : "k", 1.5); }); return q; });
    return t => { const k = part(t, .25, .8); c.forEach((q, i) => put(q, mixN(-42.5, -59.5, k) + i * mixN(24, 41, k), 0)); };
  },
  embed(g, o = {}) {
    const q = grp(g); put(q, -38, 0); R(q, -20, -20, 40, 40, "card", 5);
    if (o.ask) T(q, 0, 8, "?", "q"); else [-11, -4, 3, 10].forEach((y, i) => R(q, -13, y, [26, 20, 26, 15][i], 3, "k", 1.5));
    D(g, "M-12 0 h12 m-4 -4 l4 4 -4 4", "ar");
    const b = bars(g, 10, o.ask ? "ask" : "k2"); D(g, "M8 0 H60", "ln thin");
    return t => b.forEach((f, i) => f(part(t, .2 + i * .07, .55 + i * .07)));
  },
  store(g, o = {}) {
    const w = o.w || 124, h = o.h || 78, P = d => [(d[0] - .5) * w, (d[1] - .5) * h], r = o.r || 3.4;
    const [ax, ay] = P(ASK), by = DOTS.map((d, i) => { const [x, y] = P(d); return [Math.hypot(x - ax, y - ay), i]; }).sort((a, b) => a[0] - b[0]);
    const NEAR = by.slice(0, 3).map(x => x[1]), far = (by[2][0] + by[3][0]) / 2;
    const ring = el("circle", { cx: ax, cy: ay, class: "ring" }, g);
    const lines = NEAR.map(i => { const [x, y] = P(DOTS[i]); return [el("line", { x1: ax, y1: ay, class: "askln" }, g), x, y]; });
    const dots = DOTS.map((d, i) => { const [x, y] = P(d); return el("circle", { cx: x, cy: y, r, class: "dot" }, g); });
    const a = grp(g); el("circle", { r: r * 1.9, class: "askdot" }, a); T(a, 0, 4, "?", "qs");
    return (t, mode = "find") => {
      const add = mode === "add", f = add ? 0 : 1;
      put(a, ax, mixN(ay - 14, ay, part(t, 0, .25)), f * part(t, 0, .2));
      ring.setAttribute("r", far * part(t, .25, .65)); ring.style.opacity = f;
      lines.forEach(([l, x, y]) => { const k = f * part(t, .55, .85); l.setAttribute("x2", mixN(ax, x, k)); l.setAttribute("y2", mixN(ay, y, k)); l.style.opacity = f; });
      dots.forEach((c, i) => { const n = NEAR.includes(i), late = add && i % 5 === 2, k = late ? part(t, .1 + i * .03, .5 + i * .03) : 1; c.style.opacity = k; c.setAttribute("cy", P(DOTS[i])[1] - (1 - k) * 22); c.classList.toggle("on", (n && !add && t > .6) || (late && t < .95)); });
    };
  },
  rewrite(g) {
    const a = grp(g), b = grp(g); R(a, -60, -34, 84, 25, "card dimc", 7); T(a, -18, -17, "그건 왜 느려?", "m");
    R(b, -60, 8, 120, 25, "card askc", 7); const s = T(b, 0, 25, "", "m"); el("tspan", { class: "askt" }, s, "벡터 검색"); s.append("은 왜 느려?");
    D(g, "M0 -5 v8 m-3.5 -3.5 l3.5 3.5 3.5 -3.5", "ar");
    return t => { const k = part(t, .35, .75); put(b, 0, mixN(-10, 0, k), k); };
  },
  search(g) {
    const r = [54, 46, 37, 28].map((w, i) => { const q = grp(g); R(q, -58, -7, 34, 14, "card", 3); R(q, -53, -1.5, 24, 3, "k", 1.5); R(q, -16, -4, w * 1.3, 8, i ? "k" : "k2", 2); return q; });
    return t => r.forEach((q, i) => { const k = part(t, i * .15, i * .15 + .4); put(q, mixN(-24, 0, k), -28.5 + i * 19, k); });
  },
  rerank(g) {
    const to = [1, 3, 0, 2], r = to.map((_, i) => { const q = grp(g); R(q, -42, -7, 84, 14, "card" + (i === 2 ? " best" : ""), 3); R(q, -34, -1.5, [50, 38, 60, 44][i], 3, i === 2 ? "k2" : "k", 1.5); return q; });
    const up = D(g, "M53 24 V-24 m-5 6 l5 -6 5 6", "ar up");
    return t => { const k = part(t, .2, .75); r.forEach((q, i) => put(q, i === 2 ? -6 * Math.sin(Math.PI * k) - 6 : -6, -28.5 + mixN(i, to[i], k) * 19, mixN(1, to[i] > 1 ? .35 : 1, part(t, .75, 1)))); up.style.opacity = k; };
  },
  context(g) {
    R(g, -56, -36, 112, 72, "tray", 7);
    const r = [["질문", "askc"], ["[1]", ""], ["[2]", ""]].map(([n, c], i) => { const q = grp(g); R(q, -48, -9, 96, 18, "card " + c, 4); T(q, -42, 4, n, "b", "start"); R(q, i ? -20 : -12, -1.5, i ? 58 : 46, 3, i ? "k" : "ask", 1.5); return q; });
    return t => r.forEach((q, i) => { const k = part(t, i * .2, i * .2 + .45); put(q, mixN(26, 0, k), -22 + i * 22, k); });
  },
  gold(g) {
    const r = [0, 1].map(i => { const q = grp(g); el("circle", { cx: -40, r: 12, class: "card askc" }, q); T(q, -40, 5, "?", "q s"); D(q, "M-24 0 H10", "ln thin"); const s = grp(q); put(s, 30, 0); sheet(s, 26, 30); const c = D(q, "M24 0 l5 5 9 -10", "okm"); return [q, c]; });
    return t => r.forEach(([q, c], i) => { put(q, 0, -19 + i * 38); c.style.opacity = part(t, .2 + i * .35, .5 + i * .35); });
  },
  evalSearch(g) {
    const r = [1, 0, 1].map((ok, i) => { const q = grp(g); put(q, 0, -24 + i * 24); R(q, -56, -8, 76, 16, "card", 3); R(q, -49, -1.5, [56, 40, 48][i], 3, "k", 1.5); const m = D(q, ok ? "M33 0 l5 5 9 -10" : "M34 -5 l10 10 m0 -10 l-10 10", ok ? "okm" : "nom"); return m; });
    return t => r.forEach((m, i) => m.style.opacity = part(t, .15 + i * .25, .35 + i * .25));
  },
  evalAnswer(g) {
    const y = [-24, 0, 24]; y.forEach((v, i) => R(g, -58, v - 2.5, [48, 42, 46][i], 5, "k2", 2));
    [-16, 14].forEach((v, i) => { R(g, 26, v - 12, 32, 24, "card", 4); T(g, 42, v + 4, `[${i + 1}]`, "b"); });
    const l = [["M-6 -24 C10 -24 10 -16 24 -16", "ln"], ["M-12 0 C8 0 8 14 24 14", "ln"], ["M-7 24 H4", "ln bad"]].map(([d, c]) => { const p = D(g, d, c); p.setAttribute("pathLength", 1); return p; }), x = T(g, 11, 29, "?", "nob");
    return t => { l.forEach((p, i) => { const k = part(t, i * .25, i * .25 + .35); p.style.strokeDasharray = `${k} 2`; p.style.opacity = k ? 1 : 0; }); x.style.opacity = part(t, .8, .95); };
  },
  /* 전체 그림의 상자 */
  chat(g) {
    const a = grp(g), b = grp(g); R(a, -4, -34, 60, 26, "card askc", 9); T(a, 26, -17, "질문?", "m"); R(b, -58, 2, 76, 32, "card", 9); [11, 20].forEach((y, i) => R(b, -48, y, i ? 36 : 54, 4, "k", 2));
    return t => put(b, mixN(-14, 0, part(t, 0, .6)), 0, part(t, 0, .6));
  },
  api(g) {
    R(g, -58, -32, 116, 64, "card", 6); D(g, "M-58 -18 H58", "ln thin"); [-50, -43, -36].forEach(x => el("circle", { cx: x, cy: -25, r: 2, class: "k2" }, g));
    T(g, -48, 1, "POST /ask", "code", "start"); const o = T(g, -48, 21, "200 OK", "code ok", "start"); return t => o.style.opacity = part(t, .3, .7);
  },
  db(g) {
    R(g, -56, -34, 112, 68, "card", 4); R(g, -56, -34, 112, 14, "k", 4); D(g, "M-20 -34 V34 M18 -34 V34 M-56 -3 H56 M-56 15 H56", "ln thin");
    const h = R(g, -55, -2, 110, 16, "sel", 0); [-14, 3, 21].forEach((y, r) => [-49, -13, 25].forEach((x, c) => R(g, x, y, 14 + (r * 5 + c * 7) % 11, 4, "k2", 2)));
    return t => h.style.opacity = part(t, .2, .6);
  },
  agent(g) {
    D(g, "M-20 -23.3 A20 20 0 1 1 -40 -23.3 M-48 -24 L-40 -23.3 L-43.4 -16", "ln fat"); T(g, -30, -2.5, "판단", "b");
    const b = [["문서", -20], ["DB", 14]].map(([n, y]) => { const q = grp(g); put(q, 0, y); const r = R(q, 14, -13, 46, 26, "card", 6); T(q, 37, 4.5, n, "b"); return r; });
    const l = [D(g, "M-6 -8 L12 -19", "ln thin"), D(g, "M-6 2 L12 12", "ln thin")];
    return (t, i = 0) => b.forEach((r, j) => { const on = j === i && t > .4; r.classList.toggle("best", on); l[j].style.opacity = on ? 1 : .35; });
  },
  llm(g) {
    R(g, -58, -34, 40, 20, "card", 4); T(g, -38, -20, "문서를", "m"); R(g, -14, -34, 28, 20, "card", 4); T(g, 0, -20, "찾아", "m"); const n = grp(g); R(n, 18, -34, 40, 20, "card best", 4); T(n, 38, -20, "답한다", "m");
    const b = [["답한다", 52], ["본다", 26], ["간다", 12]].map(([s, w], i) => { T(g, -20, 1 + i * 14, s, "m", "end"); const r = R(g, -12, -6 + i * 14, w, 7, i ? "k" : "k2", 2); return [r, w]; });
    return t => { b.forEach(([r, w]) => r.setAttribute("width", w * part(t, 0, .5) + 1)); put(n, 0, mixN(12, 0, part(t, .55, .85)), part(t, .55, .85)); };
  }
};

/* ── RAG 영역: 문서가 들어오는 길과 질문이 오는 길이 pgvector에서 만난다 ── */
const RAG = {
  docs: ["문서", "docs", "PDF, 웹 페이지, 글 파일처럼 형식이 제각각인 원본입니다."],
  parse: ["Parsing", "parse", "파일에서 글자와 구조(제목·문단·표)를 꺼냅니다."],
  chunk: ["Chunking", "chunk", "긴 글을 찾기 좋은 크기로 자릅니다. 문맥이 끊기지 않게 이웃한 조각끼리 끝을 조금 겹칩니다."],
  embed: ["Embedding", "embed", "글의 뜻을 숫자 묶음(벡터)으로 바꿉니다. 문서와 질문을 같은 모델로 바꿔야 서로 비교할 수 있습니다."],
  store: ["pgvector", "store", "벡터를 저장해 두는 곳입니다. 뜻이 비슷한 글은 가까이 모여 있어서, 질문 근처를 보면 관련 문서가 나옵니다."],
  rewrite: ["Query Rewrite", "rewrite", "앞 대화를 알아야 통하는 질문을, 그 문장만 봐도 뜻이 통하는 질문으로 바꿉니다."],
  search: ["Retrieval", "search", "질문과 가까운 순서대로 후보를 넉넉히 가져옵니다."],
  rerank: ["Reranking", "rerank", "질문과 후보를 한 쌍씩 함께 읽고 순서를 다시 매겨, 정말 맞는 것만 위로 올립니다."],
  context: ["Context", "context", "고른 근거에 번호와 출처를 붙여 질문과 함께 묶습니다. LLM은 이 묶음을 보고 답합니다."],
  gold: ["Gold Dataset", "gold", "질문마다 찾아야 할 정답 문서를 사람이 미리 정해 둔 시험지입니다."],
  evalSearch: ["검색 평가", "evalSearch", "정답 문서를 빠뜨리지 않았는지, 위쪽에 잘 올렸는지 봅니다."],
  evalAnswer: ["답변 평가", "evalAnswer", "답의 문장마다 근거가 있는지 봅니다. 근거 없는 문장은 지어낸 말일 수 있습니다."]
};
function ragScene() {
  const m = narrow.matches;
  const L = m ? { W: 430, H: 930, w: 126, h: 118,
      n: { docs: [73, 92], parse: [215, 92], chunk: [357, 92], rewrite: [215, 262], embed: [357, 262], store: [286, 440, 268, 172], search: [357, 622], rerank: [215, 622], context: [73, 622], agent: [73, 262, 126, 118], evalAnswer: [73, 830], gold: [215, 830], evalSearch: [357, 830] },
      heads: [[10, 20, "문서를 넣을 때"], [10, 190, "질문이 올 때"]], frame: [4, 732, 422, 170, "잘 찾고, 잘 답했는지 볼 때", 14, 758],
      p: { a: ["docs", "parse"], b: ["parse", "chunk"], c: ["chunk", "embed"], d: ["embed", [357, 440]], q1: ["agent", "rewrite"], q2: ["rewrite", "embed"], s: [[357, 440], "search"], r: ["search", "rerank"], x: ["rerank", "context"], back: ["context", "agent"] },
      tap: [[[357, 622], [357, 830]], [[73, 262], [18, 262], [18, 715], [73, 715], [73, 830]], [[215, 830], [357, 830]], [[215, 830], [73, 830]]] }
    : { W: 1240, H: 742, w: 152, h: 128,
      n: { docs: [84, 100], parse: [266, 100], chunk: [448, 100], rewrite: [266, 288], embed: [636, 194, 158, 316], store: [872, 194, 238, 316], search: [1148, 100], rerank: [1148, 288], context: [636, 456], agent: [84, 372, 152, 296], evalAnswer: [448, 652], gold: [800, 652], evalSearch: [1148, 652] },
      heads: [[8, 22, "문서를 넣을 때"], [190, 210, "질문이 올 때"]], frame: [352, 552, 882, 180, "잘 찾고, 잘 답했는지 볼 때", 540, 576],
      p: { a: ["docs", "parse"], b: ["parse", "chunk"], c: ["chunk", [636, 100]], d: [[636, 100], [872, 100]], q1: [[84, 288], "rewrite"], q2: ["rewrite", [636, 288]], d2: [[636, 288], [872, 288]], s: [[872, 100], "search"], r: ["search", "rerank"], x: ["rerank", [1148, 456], "context"], back: ["context", [84, 456]] },
      tap: [[[1148, 456], [1148, 652]], [[84, 456], [84, 652], [448, 652]], [[800, 652], [1148, 652]], [[800, 652], [448, 652]]] };
  const at = v => typeof v === "string" ? L.n[v].slice(0, 2) : v, P = {};
  for (const k in L.p) P[k] = L.p[k].map(at);
  P.d2 ||= P.d;
  const svg = el("svg", { viewBox: `0 0 ${L.W} ${L.H}`, role: "group", "aria-label": "RAG 그림. 문서는 Parsing, Chunking, Embedding을 거쳐 pgvector에 저장됩니다. Agent가 보낸 질문은 다듬어지고 같은 모델로 벡터가 되어 pgvector에서 가까운 문서를 찾습니다. 후보는 다시 순서를 매긴 뒤 근거로 묶여 Agent로 돌아갑니다. 아래에서는 정답과 비교해 검색과 답변을 평가합니다." });
  const [fx, fy, fw, fh, ft, tx, ty] = L.frame;
  el("rect", { x: fx, y: fy, width: fw, height: fh, rx: 16, class: "evalf" }, svg);
  L.tap.forEach(p => el("path", { class: "tapl", d: line(p) }, svg));
  Object.entries(P).forEach(([k, p]) => { if (!(m && k === "d2")) pipe(svg, p); });
  L.heads.forEach(([x, y, s]) => el("text", { x, y, class: "rowname" }, svg, s));
  el("text", { x: tx, y: ty, class: "rowname" }, svg, ft);
  const toks = grp(svg), up = {}, box = {};
  const col = { rewrite: "--d3", gold: "--d5", evalSearch: "--d5", evalAnswer: "--d5" };
  for (const k in RAG) {
    const [x, y, w = L.w, h = L.h] = L.n[k], [name, viz, txt] = RAG[k];
    const g = box[k] = el("g", { class: "box", role: "button", tabindex: 0, "aria-haspopup": "dialog", "aria-label": `${name}. ${txt}`, style: `--c: var(${col[k] || "--d2"})` }, svg);
    el("rect", { class: "node", x: x - w / 2, y: y - h / 2, width: w, height: h, rx: 14 }, g);
    el("text", { class: "t" + (m ? " sm" : ""), x, y: y - h / 2 + 23, "text-anchor": "middle" }, g, name);
    const add = (dx, dy, o, v = viz) => { const q = grp(g); q.setAttribute("transform", `translate(${x + dx} ${y + dy}) scale(${m && k !== "store" ? .9 : 1})`); return VIZ[v](q, o); };
    if (k === "store") up.store = add(0, 12, { w: w - 34, h: h - 62, r: m ? 5 : 6 });
    else if (k === "embed" && !m) { up.embed = add(0, -78); up.embedQ = add(0, 92, { ask: 1 }); el("text", { class: "s", x, y: y + 12, "text-anchor": "middle" }, g, "같은 모델로"); }
    else up[k] = add(0, 12);
    if (k === "embed" && m) up.embedQ = up.embed;
    const see = el("g", { class: "see", transform: `translate(${x + w / 2 - 3} ${y - h / 2 + 3})` }, g);
    el("circle", { r: 9 }, see); el("path", { d: "M-3.5 0 H3.5 M0 -3.5 V3.5" }, see);
    const open = () => openPop("RAG", name, txt, viz);
    g.addEventListener("click", open);
    g.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); open(); } });
  }
  /* 가장자리: 질문이 오고 근거가 돌아가는 곳. 여기만 다른 영역으로 간다 */
  const [x, y, w, h] = L.n.agent, a = el("a", { href: "../agent/", class: "gate", style: "--c: var(--d3)", "aria-label": "Agent 영역으로 이동. 질문을 보내고 근거를 받는 곳입니다." }, svg);
  el("rect", { class: "node", x: x - w / 2, y: y - h / 2, width: w, height: h, rx: 14 }, a);
  const mid = m ? y : y + 6;
  el("text", { class: "t" + (m ? " sm" : ""), x, y: m ? y - 34 : mid - 34, "text-anchor": "middle" }, a, "Agent");
  el("text", { class: "s", x, y: m ? y - 12 : y - h / 2 + 68, "text-anchor": "middle" }, a, "질문을 보내고");
  el("text", { class: "s", x, y: m ? y + 6 : y + h / 2 - 60, "text-anchor": "middle" }, a, "근거를 받는다");
  R(a, x - 54, mid + (m ? 20 : -12), 108, 28, "gobtn", 14); el("text", { class: "gotxt", x, y: mid + (m ? 38.5 : 6.5), "text-anchor": "middle" }, a, "Agent 영역 ›");
  host.replaceChildren(svg);

  /* 흐르는 조각: 지나온 단계에 따라 모양이 바뀐다 */
  const K = {
    doc(g) { sheet(g, 26, 32, "pg f"); T(g, 0, 6, "PDF", "b"); }, text(g) { R(g, -16, -13, 32, 26, "card", 4); [-7, 0, 7].forEach((v, i) => R(g, -11, v - 1.5, [22, 16, 20][i], 3, "k2", 1.5)); },
    chunk(g) { [-14, 0, 14].forEach(v => { R(g, v - 6, -11, 12, 22, "card", 3); R(g, v - 2, -7, 4, 14, "k2", 1); }); },
    vec(g) { R(g, -27, -15, 54, 30, "card", 6); bars(g, -23.5, "k2", VEC.map(v => v * .7)).forEach(f => f(1)); },
    ask(g) { el("circle", { r: 14, class: "askdot" }, g); T(g, 0, 6, "?", "qs big"); }, askvec(g) { R(g, -27, -15, 54, 30, "card askc", 6); bars(g, -23.5, "ask", VEC.map(v => v * .7)).forEach(f => f(1)); },
    cards(g) { [-6, 0, 6].forEach(v => R(g, -14 + v, -10 - v, 28, 18, "card", 3)); }, proof(g) { R(g, -18, -13, 36, 26, "card best", 5); T(g, 0, 5, "근거", "b"); }
  }, tok = {};
  for (const k in K) { tok[k] = el("g", { style: "--c: var(--d2)" }, toks); K[k](tok[k]); tok[k].style.opacity = 0; }
  /* [시작, 끝, 상자 | 조각, 길, 설명] 초 단위 */
  const TL = []; let c = 0;
  const go = (k, p, s = .85) => { TL.push([c, c += s, null, k, p]); }, work = (b, u, s, say, mode) => { TL.push([c, c += s, b, u, null, say, mode]); };
  go("doc", "a"); work("parse", "parse", 1.4, "파일에서 글자를 꺼냅니다"); go("text", "b"); work("chunk", "chunk", 1.4, "찾기 좋은 크기로 자릅니다"); go("chunk", "c"); work("embed", "embed", 1.4, "조각의 뜻을 벡터로 바꿉니다"); go("vec", "d"); work("store", "store", 1.5, "뜻이 비슷한 것끼리 가까이 저장됩니다", "add");
  go("ask", "q1"); work("rewrite", "rewrite", 1.6, "질문을 혼자서도 뜻이 통하게 다듬습니다"); go("ask", "q2", 1.1); work("embed", "embedQ", 1.3, "질문도 같은 모델로 벡터가 됩니다"); go("askvec", "d2"); work("store", "store", 2, "질문과 가까운 문서를 찾습니다");
  go("cards", "s", .8); work("search", "search", 1.4, "가까운 순서로 후보를 가져옵니다"); go("cards", "r", .7); work("rerank", "rerank", 1.6, "정말 맞는 것을 위로 올립니다"); go("proof", "x", 1.3); work("context", "context", 1.4, "근거에 출처를 붙여 묶습니다"); go("proof", "back", 1.3);
  work("gold", "gold", 1.3, "미리 정해 둔 정답을 꺼냅니다"); work("evalSearch", "evalSearch", 1.6, "정답 문서를 찾았는지 봅니다"); work("evalAnswer", "evalAnswer", 1.8, "답이 근거에서 나왔는지 봅니다"); c += .8;
  const seen = [...new Set(Object.values(up))], say = document.querySelector(".say");
  seen.forEach(f => f(1));
  let was = null;
  const frame = s => {
    const i = TL.findIndex(e => s >= e[0] && s < e[1]), e = TL[i];
    if (was && was !== e) { if (was[2]) { up[was[3]](1); box[was[2]].classList.remove("hot"); } else tok[was[3]].style.opacity = 0; }
    was = e; if (!e) return;
    const k = (s - e[0]) / (e[1] - e[0]);
    if (e[2]) { up[e[3]](Math.min(1, k / .8), e[6]); box[e[2]].classList.add("hot"); say.textContent = e[5]; }
    else { const [px, py] = along(P[e[4]], ez(k)); put(tok[e[3]], px, py, 1); }
  };
  window.ragSeek = frame;   // 장면 확인용
  if (still) { say.textContent = "문서와 질문이 pgvector에서 만나 근거가 됩니다"; return; }
  play(c, frame);
}
