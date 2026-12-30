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
    R(g, -58, -34, 40, 20, "card", 4); T(g, -38, -20, "하늘", "m"); R(g, -14, -34, 28, 20, "card", 4); T(g, 0, -20, "은", "m"); const n = grp(g); R(n, 18, -34, 40, 20, "card best", 4); T(n, 38, -20, "맑다", "m");
    const b = [["맑다", 52], ["흐리다", 26], ["높다", 12]].map(([s, w], i) => { T(g, -20, 1 + i * 14, s, "m", "end"); const r = R(g, -12, -6 + i * 14, w, 7, i ? "k" : "k2", 2); return [r, w]; });
    return t => { b.forEach(([r, w]) => r.setAttribute("width", w * part(t, 0, .5) + 1)); put(n, 0, mixN(12, 0, part(t, .55, .85)), part(t, .55, .85)); };
  },
  /* API·DB */
  request(g) {
    R(g, -58, -36, 116, 72, "card", 6); R(g, -51, -29, 38, 16, "k2", 4); T(g, -32, -17.5, "POST", "b inv"); T(g, -7, -17, "/items", "code s", "start");
    const r = [["title", 40], ["category", 26]].map(([n, w], i) => { const q = grp(g); T(q, -50, 5 + i * 18, n, "m", "start"); R(q, 4, -1 + i * 18, w, 6, "ask", 2); return q; });
    return t => r.forEach((q, i) => { const k = part(t, i * .3, .4 + i * .3); put(q, mixN(-10, 0, k), 0, k); });
  },
  router(g) {
    el("circle", { cx: -48, cy: 0, r: 7, class: "ask" }, g);
    const r = [["GET", -26], ["POST", 0], ["DELETE", 26]].map(([n, y]) => { const l = D(g, `M-40 0 C-22 0 -26 ${y} -6 ${y}`, "ln"), c = R(g, -4, y - 10, 62, 20, "card", 5); T(g, 27, y + 4, n, "b"); return [l, c]; });
    return t => r.forEach(([l, c], i) => { const on = i === 1 && t > .5; l.style.opacity = on ? 1 : .3; c.classList.toggle("best", on); });
  },
  validate(g) {
    const r = [["글자", 1], ["숫자", 1], ["빈칸", 0]].map(([n, ok], i) => { const y = -24 + i * 24; R(g, -56, y - 9, 80, 18, "card" + (ok ? "" : " badc"), 4); T(g, -16, y + 4, n, "m"); return D(g, ok ? `M34 ${y} l5 5 9 -10` : `M35 ${y - 5} l10 10 m0 -10 l-10 10`, ok ? "okm" : "nom"); });
    return t => r.forEach((m, i) => m.style.opacity = part(t, .15 + i * .25, .35 + i * .25));
  },
  orm(g, o = {}) {
    const obj = x => { R(g, x, -21, 46, 42, "card askc", 9); [-9, 0, 9].forEach((y, i) => R(g, x + 9, y - 2, [28, 20, 24][i], 4, "ask", 1.5)); }, row = x => { const q = grp(g); [0, 1, 2].forEach(i => { R(q, x + i * 17, -9, 17, 18, "card", 1); R(q, x + 4 + i * 17, -2, 9, 4, "k2", 1.5); }); return q; };
    let mv;
    if (o.back) { mv = row(8); obj(-60); D(g, "M4 0 h-12 m4 -4 l-4 4 4 4", "ar"); } else { obj(-60); mv = row(8); D(g, "M-10 0 h12 m-4 -4 l4 4 -4 4", "ar"); }
    return t => put(mv, o.back ? 0 : mixN(-14, 0, part(t, .2, .7)), 0, o.back ? mixN(.3, 1, part(t, 0, .4)) : part(t, .2, .7));
  },
  tables(g, o = {}) {
    const w = o.w || 124, h = o.h || 78, tall = h > w, tw = tall ? w * .8 : w * .43, th = tall ? h * .4 : h * .86;
    const tab = (x, y, rows, name) => { R(g, x, y, tw, th, "card", 4); const rh = th / (rows + 1); R(g, x, y, tw, rh, "k", 4); T(g, x + tw / 2, y + rh / 2 + 4, name, "b"); const out = []; for (let i = 1; i <= rows; i++) { const q = grp(g); R(q, x + 1, y + rh * i, tw - 2, rh - 1, "sel", 0).style.opacity = 0; [.1, .42, .74].forEach((f, c) => R(q, x + tw * f, y + rh * (i + .5) - 2, tw * (.12 + ((i + c) % 3) * .035), 4, c === (tall ? 2 : 0) ? "ask" : "k2", 1.5)); out.push(q); } return out; };
    const a = tall ? [-w / 2, -h / 2] : [-w / 2, -th / 2], b = tall ? [w / 2 - tw, h / 2 - th] : [w / 2 - tw, -th / 2];
    const A = tab(a[0], a[1], 3, "분류"), B = tab(b[0], b[1], 3, "지식"), rh = th / 4;
    const y1 = a[1] + rh * 2.5, y2 = b[1] + rh * 3.5, link = D(g, tall ? `M${a[0] + tw} ${y1} H${w / 2 + 3} V${b[1] - 3}` : `M${a[0] + tw} ${y1} C${a[0] + tw + 10} ${y1} ${b[0] - 10} ${y2} ${b[0]} ${y2}`, "ln fat link");
    link.setAttribute("pathLength", 1);
    return t => { const n = B[2], k = part(t, .1, .45); put(n, 0, mixN(-8, 0, k), k); n.firstChild.style.opacity = k; const l = part(t, .5, .85); link.style.strokeDasharray = `${l} 2`; link.style.opacity = l ? 1 : 0; A[1].firstChild.style.opacity = l; };
  },
  response(g) {
    R(g, -58, -36, 116, 72, "card", 6); const a = grp(g); R(a, -51, -29, 38, 16, "okf", 4); T(a, -32, -17.5, "201", "b inv"); T(a, -7, -17, "Created", "m", "start");
    const r = [["id", 14], ["title", 40]].map(([n, w], i) => { const q = grp(g); T(q, -50, 5 + i * 18, n, "m", "start"); R(q, 4, -1 + i * 18, w, 6, "k2", 2); return q; });
    return t => { a.style.opacity = part(t, 0, .3); r.forEach((q, i) => q.style.opacity = part(t, .3 + i * .2, .6 + i * .2)); };
  },
  join(g) {
    const L = [0, 1, 2].map(i => { const q = grp(g); R(q, -30, -8, 30, 16, "card", 2); R(q, -24, -2, 16, 4, "k2", 1.5); return q; }), M = [0, 1, 2].map(i => { const q = grp(g); R(q, 0, -8, 30, 16, "card askc", 2); R(q, 6, -2, 16, 4, "ask", 1.5); return q; });
    return t => { const k = part(t, .2, .7); L.forEach((q, i) => put(q, mixN(-26, 0, k), -20 + i * 20)); M.forEach((q, i) => put(q, mixN(26, 0, k), -20 + i * 20)); };
  },
  constraint(g) {
    R(g, 14, -34, 44, 68, "card", 4); [-22, -6, 10].forEach(y => R(g, 21, y, 30, 5, "k2", 2)); D(g, "M4 -36 V36", "ln fat");
    const q = grp(g); R(q, -18, -9, 32, 18, "card badc", 4); R(q, -11, -2, 18, 4, "badf", 1.5); const x = D(g, "M-46 -26 l12 12 m0 -12 l-12 12", "nom");
    return t => { put(q, t < .45 ? mixN(-48, -12, part(t, 0, .45)) : mixN(-12, -40, part(t, .45, .8)), 0); x.style.opacity = part(t, .45, .6); };
  },
  transaction(g) {
    R(g, -56, -34, 66, 68, "tray", 7); const s = [0, 1].map(i => { const q = grp(g); R(q, -48, -26 + i * 28, 50, 22, "card", 4); T(q, -23, -11 + i * 28, `SQL ${i + 1}`, "b"); return q; });
    const up = [D(g, "M16 -10 L28 -20", "ln"), D(g, "M16 10 L28 20", "ln bad")]; const a = T(g, 32, -18, "확정", "b", "start"), b = T(g, 32, 28, "취소", "b", "start");
    return t => { s.forEach((q, i) => q.style.opacity = part(t, i * .2, .25 + i * .2)); [up[0], a].forEach(e => e.style.opacity = part(t, .5, .7)); [up[1], b].forEach(e => e.style.opacity = part(t, .7, .9)); };
  },
  migration(g) {
    const c = i => { const q = grp(g); R(q, -52, -32, 32, 64, i === 2 ? "card best askc" : "card", 3); R(q, -52, -32, 32, 14, i === 2 ? "ask" : "k", 3); [-9, 6, 21].forEach(y => R(q, -46, y, i === 2 ? 0.1 : 18, 4, "k2", 1.5)); return q; };
    const q = [0, 1, 2].map(c); T(q[2], -36, 8, "+", "q s"); return t => q.forEach((e, i) => put(e, i * 34 + (i === 2 ? mixN(26, 2, part(t, .2, .7)) : 0), 0, i === 2 ? part(t, .2, .6) : 1));
  },
  /* LLM */
  prompt(g) {
    R(g, -56, -36, 112, 72, "card", 6); const r = ["할 일", "지킬 것", "답 형식"].map((n, i) => { const q = grp(g); T(q, -48, -17 + i * 22, n, "b", "start"); R(q, -4, -23.5 + i * 22, [50, 40, 46][i], 5, "k", 2); return q; });
    return t => r.forEach((q, i) => q.style.opacity = part(t, i * .25, .3 + i * .25));
  },
  budget(g) {
    R(g, -58, -34, 74, 68, "tray", 7); const c = [["질문", 1], ["근거", 1], ["대화", 1], ["나머지", 0]].map(([n, ok], i) => { const q = grp(g); R(q, 0, 0, ok ? 62 : 38, 18, "card" + (ok ? "" : " dimc"), 4); T(q, ok ? 31 : 19, 13, n, "m"); return q; });
    return t => c.forEach((q, i) => { const k = part(t, i * .18, .35 + i * .18); i < 3 ? put(q, mixN(-20, -52, k), -29 + i * 20, k) : put(q, mixN(12, 21, k), -9, k); });
  },
  send(g) {
    R(g, -58, -20, 44, 40, "card askc", 6); [-9, 0, 9].forEach((y, i) => R(g, -50, y - 2, [28, 20, 25][i], 4, "ask", 1.5)); const a = D(g, "M-6 0 h24 m-6 -6 l6 6 -6 6", "ar up");
    R(g, 26, -20, 34, 40, "card", 8); T(g, 43, 5, "모델", "b"); return t => put(a, mixN(-8, 2, part(t, .1, .7)), 0, part(t, 0, .3));
  },
  stream(g) {
    R(g, -58, -20, 116, 40, "card", 8); const q = ["문서", "에서", "찾은", "답"].map((s, i) => T(g, [-37, -10, 18, 41][i], 5, s, "m")); return t => q.forEach((e, i) => e.style.opacity = part(t, .05 + i * .22, .15 + i * .22));
  },
  api2(g) { const a = grp(g), b = grp(g); a.setAttribute("transform", "translate(0 -20) scale(.9)"); b.setAttribute("transform", "translate(0 24) scale(.9)"); const f = VIZ.send(a), h = VIZ.stream(b); return t => { f(cl(t * 2.2)); h(cl(t * 2 - 1)); }; },
  token(g) {
    const q = [["오늘", 38, "312"], ["하늘", 38, "941"], ["은", 28, "88"]].map(([s, w, id]) => { const e = grp(g); R(e, 0, -26, w, 24, "card", 4); T(e, w / 2, -10, s, "m"); const n = T(e, w / 2, 22, id, "code s"); return [e, n]; });
    return t => { const k = part(t, .1, .5), n = part(t, .55, .85); [[-52, -59], [-14, -14], [24, 31]].forEach(([a, b], i) => { put(q[i][0], mixN(a, b, k), 0); q[i][1].style.opacity = n; }); };
  },
  tokvec(g) {
    const c = [0, 1, 2].map(i => { const x = -40 + i * 40; R(g, x - 16, -34, 32, 16, "card", 4); T(g, x, -22.5, ["312", "941", "88"][i], "b"); return [[10, 6, 14], [5, 13, 8], [14, 9, 4]][i].map((v, j) => [R(g, x - 12 + j * 9, 0, 6, 1, "k2", 1), v * 2]); });
    return t => c.forEach((b, i) => b.forEach(([r, v], j) => { const h = Math.max(1, v * part(t, i * .2 + j * .06, .4 + i * .2 + j * .06)); r.setAttribute("height", h); r.setAttribute("y", 32 - h); }));
  },
  attention(g) {
    const X = [-41, 0, 41], arc = [[0, 1.6], [1, 5.5]].map(([i, w]) => { const p = D(g, `M41 6 C41 ${i ? -14 : -44} ${X[i]} ${i ? -14 : -44} ${X[i]} 6`, "ln hotl"); p.setAttribute("pathLength", 1); p.style.strokeWidth = w; return p; });
    ["오늘", "하늘", "은"].forEach((s, i) => { R(g, X[i] - 18, 8, 36, 24, "card" + (i === 2 ? " best" : ""), 4); T(g, X[i], 24, s, "m"); });
    return t => arc.forEach((p, i) => { const k = part(t, .15 + i * .25, .55 + i * .25); p.style.strokeDasharray = `${k} 2`; p.style.opacity = k ? 1 : 0; });
  },
  outcheck(g) {
    R(g, -58, -34, 60, 68, "card", 6); T(g, -52, -16, "{", "code", "start"); [-6, 8].forEach((y, i) => R(g, -42, y - 3, [34, 26][i], 5, "k2", 2)); T(g, -52, 27, "}", "code", "start");
    const r = ["형식", "내용"].map((n, i) => { const y = -13 + i * 27; T(g, 12, y + 4, n, "b", "start"); return D(g, `M38 ${y} l5 5 9 -10`, "okm"); }); return t => r.forEach((m, i) => m.style.opacity = part(t, .25 + i * .35, .5 + i * .35));
  },
  retry(g) {
    const X = [-52, -28, 4, 50]; const d = X.map((x, i) => i < 3 ? D(g, `M${x - 5} -5 l10 10 m0 -10 l-10 10`, "nom") : D(g, `M${x - 7} 0 l5 5 9 -10`, "okm")), w = [0, 1, 2].map(i => { const p = D(g, `M${X[i] + 3} 14 Q${(X[i] + X[i + 1]) / 2} ${[24, 30, 40][i]} ${X[i + 1] - 3} 14`, "ar up"); p.setAttribute("pathLength", 1); return p; });
    T(g, 0, -22, "점점 길게 기다린다", "m"); return t => { d.forEach((e, i) => e.style.opacity = t >= [0, .18, .45, .85][i] ? 1 : 0); w.forEach((p, i) => { const k = cl((t - [.02, .2, .47][i]) / [.16, .25, .38][i]); p.style.strokeDasharray = `${k} 2`; p.style.opacity = k ? 1 : 0; }); };
  },
  cache(g) {
    const q = [-20, 20].map(y => { el("circle", { cx: -48, cy: y, r: 9, class: "askdot" }, g); T(g, -48, y + 4, "?", "qs"); return y; });
    const l = D(g, "M-36 -20 H26", "ln"), r = D(g, "M-36 20 H-8", "ln hotl"); [l, r].forEach(p => p.setAttribute("pathLength", 1)); R(g, 28, -32, 32, 24, "card", 6); T(g, 44, -16, "모델", "m"); R(g, -6, 7, 66, 26, "card best", 6); T(g, 27, 24, "저장한 답", "m");
    return t => [l, r].forEach((p, i) => { const k = i ? part(t, .7, .8) : part(t, 0, .6); p.style.strokeDasharray = `${k} 2`; p.style.opacity = k ? 1 : 0; });
  },
  routing(g) {
    const m = [[-19, 24, "빠른 모델"], [19, 34, "큰 모델"]].map(([y, h, n]) => { D(g, `M-30 ${y} H-6`, "ln thin"); const r = R(g, -4, y - h / 2, 62, h, "card", 6); T(g, 27, y + 4, n, "m"); return r; });
    [["쉬움", -19], ["어려움", 19]].forEach(([s, y]) => T(g, -45, y + 4, s, "b")); return t => m.forEach((r, i) => r.classList.toggle("best", i ? t > .6 : t > .2));
  },
  usage(g) {
    const r = [["입력", 52], ["출력", 34]].map(([n, w], i) => { T(g, -56, -16 + i * 20, n, "b", "start"); return [R(g, -26, -25 + i * 20, w, 11, i ? "k2" : "ask", 2), w]; }); D(g, "M-56 14 H56", "ln thin"); const s = T(g, 0, 31, "토큰 수 = 비용", "b");
    return t => { r.forEach(([e, w], i) => e.setAttribute("width", 1 + w * part(t, i * .25, .45 + i * .25))); s.style.opacity = part(t, .7, .95); };
  },
  /* Agent */
  history(g) {
    const r = [["질문", "askc"], ["요청", ""], ["결과", "okc"]].map(([n, c], i) => { const q = grp(g); R(q, i ? -56 : -30, -10, 86, 20, "card " + c, 7); T(q, (i ? -56 : -30) + 8, 4, n, "b", "start"); R(q, i ? -18 : 8, -2, 38, 4, i ? "k" : "ask", 1.5); return q; });
    return t => r.forEach((q, i) => { const k = part(t, i * .28, .35 + i * .28); put(q, 0, -24 + i * 24 + (1 - k) * 8, k); });
  },
  judge(g, o = {}) {
    const w = o.w || 124, h = o.h || 78, n = 3, gap = h / n, bh = Math.min(gap - 5, 44), r = ["문서 검색", "DB 조회", "답하기"].map((s, i) => { const y = -h / 2 + gap * (i + .5); const e = R(g, -w / 2, y - bh / 2, w, bh, "card", 7); const c = el("circle", { cx: -w / 2 + 16, cy: y, r: 5, class: "pickdot" }, g); T(g, 8, y + 4.5, s, h > 100 ? "l" : "b"); return [e, c]; });
    return (t, mode = 0) => r.forEach(([e, c], i) => { const on = t > .55 ? i === mode : Math.floor(t * 11) % 3 === i; e.classList.toggle("best", on); c.classList.toggle("on", on); });
  },
  toolcall(g, o = {}) {
    R(g, -58, -34, 116, 68, "card", 6); const a = [["도구", "문서 검색"], ["입력", "느린 이유"]].map(([k, v], i) => { const q = grp(g); T(q, -48, -8 + i * 25, k, "m", "start"); R(q, -20, -21 + i * 25, 70, 19, i ? "card askc" : "card best", 4); return [q, T(q, 15, -7.5 + i * 25, v, "b")]; });
    return (t, mode = 0) => { a[0][1].textContent = mode ? "DB 조회" : "문서 검색"; a[1][1].textContent = mode ? "보고서 번호" : "느린 이유"; a.forEach(([q], i) => q.style.opacity = part(t, .1 + i * .35, .4 + i * .35)); };
  },
  exec(g, o = {}) {
    const w = o.w || 124, h = o.h || 78, wide = w > h * 2.2, r = ["문서 검색", "DB 조회"].map((s, i) => { const cw = wide ? w / 2 - 6 : w, ch = wide ? h : h / 2 - 5, x = wide ? (i ? 6 : -w / 2) : -w / 2, y = wide ? -h / 2 : (i ? 5 : -h / 2); const e = R(g, x, y, cw, ch, "card", 7); T(g, x + cw / 2, y + ch / 2 - 2, s, "b"); R(g, x + 12, y + ch / 2 + 6, cw - 24, 6, "pale", 3); return [e, R(g, x + 12, y + ch / 2 + 6, 1, 6, "okf", 3), cw - 24]; });
    return (t, mode = 0) => r.forEach(([e, b, bw], i) => { e.classList.toggle("best", i === mode); b.setAttribute("width", i === mode ? Math.max(1, bw * part(t, .1, .9)) : 0); });
  },
  toolmsg(g) {
    const a = grp(g), b = grp(g); R(a, -58, -32, 74, 24, "card", 5); T(a, -50, -16, "요청", "b", "start"); T(a, 8, -16, "#1", "b", "end"); R(b, -16, 8, 74, 24, "card okc", 5); T(b, -8, 24, "결과", "b", "start"); T(b, 50, 24, "#1", "b", "end");
    const l = D(g, "M4 -6 C4 4 44 -4 44 6", "ln hotl"); return t => { const k = part(t, .1, .5); put(b, mixN(12, 0, k), 0, k); l.style.opacity = part(t, .55, .8); };
  },
  answer(g) {
    R(g, -58, -36, 116, 72, "card", 7); const r = [52, 42, 48].map((w, i) => { const q = grp(g); R(q, -48, -22 + i * 20, w, 5, "k2", 2); const b = grp(q); R(b, 24, -28 + i * 20, 24, 16, "card okc", 4); T(b, 36, -16 + i * 20, `[${i % 2 + 1}]`, "b"); return q; });
    return t => r.forEach((q, i) => q.style.opacity = part(t, i * .25, .3 + i * .25));
  },
  schema(g) {
    R(g, -56, -36, 112, 72, "card", 6); R(g, -56, -36, 112, 17, "k", 6); T(g, 0, -23.5, "문서 검색", "b"); const r = ["언제 쓰나", "무엇을 넣나"].map((s, i) => { const y = 1 + i * 22; return [T(g, -48, y, s, "m", "start"), R(g, 16, y - 6, 32, 5, "k2", 2)]; }); return t => r.forEach((p, i) => p.forEach(e => e.style.opacity = part(t, .15 + i * .35, .5 + i * .35)));
  },
  argcheck(g) {
    const r = [["번호 63", 1], ["번호 -1", 0]].map(([s, ok], i) => { const q = grp(g), y = -18 + i * 36; R(q, -30, -11, 60, 22, "card" + (ok ? "" : " badc"), 5); T(q, 0, 4, s, "m"); return [q, y, ok]; }); D(g, "M8 -36 V-28 M8 -8 V8 M8 28 V36", "ln fat"); const x = D(g, "M40 13 l10 10 m0 -10 l-10 10", "nom");
    return t => { r.forEach(([q, y, ok], i) => { const k = part(t, i * .4, .5 + i * .4); put(q, ok ? mixN(-30, 32, k) : mixN(-34, -28, k), y); }); x.style.opacity = part(t, .8, .95); };
  },
  limit(g) {
    const r = [0, 1, 2].map(i => { const x = -44 + i * 30; el("circle", { cx: x, cy: -6, r: 11, class: "card" }, g); const f = el("circle", { cx: x, cy: -6, r: 11, class: "k2" }, g); T(g, x, -2, i + 1, "b inv"); return f; }); const s = grp(g); D(s, "M38 -17 h12 l8 8 v8 l-8 8 h-12 l-8 -8 v-8 z", "stopf"); T(s, 44, -1, "끝", "b inv"); T(g, 0, 29, "정한 횟수까지만", "m");
    return t => { r.forEach((f, i) => f.style.opacity = part(t, i * .22, .15 + i * .22)); s.style.opacity = part(t, .72, .85); };
  },
  perm(g) {
    const r = [["읽기", 1], ["지우기", 0]].map(([s, ok], i) => { const y = -18 + i * 36; R(g, -56, y - 12, 66, 24, "card" + (ok ? "" : " badc"), 6); T(g, -23, y + 4, s, "b"); return D(g, ok ? `M26 ${y} l6 6 11 -12` : `M28 ${y - 6} l12 12 m0 -12 l-12 12`, ok ? "okm" : "nom"); }); return t => r.forEach((m, i) => m.style.opacity = part(t, .2 + i * .35, .45 + i * .35));
  }
};
