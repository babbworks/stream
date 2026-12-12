// STREAM supporting documents: drawing and arithmetic helpers for splashsheets.
// Guide: docs/style/supporting-documents.md. No dependencies; load with <script src>.
// Everything a sheet shows about a position is computed here from c, never typed by hand.

const Stream = (() => {
  const OPS = ["∈", "≡", "⊢", "→"], STRUCK = ["∉", "≢", "⊬", "↛"], REL = ["in", "is", "may", "to"];
  const bit = (c, k) => (c >> k) & 1;
  const fields = c => ({ D: bit(c, 0), R: (c >> 1) & 3, O: bit(c, 3), M: bit(c, 4), S: bit(c, 5), F: bit(c, 6) });
  const br = n => String.fromCodePoint(0x2800 + n);

  // Set A: operator, struck for undo; one mark per 1 bit; phase as corners, sample as a ratio mark.
  function setA(c, opens = 1, closes = 1) {
    const f = fields(c);
    let g = (f.D ? STRUCK : OPS)[f.R] + (f.O ? "†" : "");
    if (f.M) g = "◇" + g;
    if (f.S) g = "∎" + g;
    if (f.F) g = "⟨" + g + "⟩";
    if (!opens && !closes) return "∶" + g;
    return (opens ? "⌜" : "") + g + (closes ? "⌟" : "");
  }

  // Byte 2: extended, opens, closes, roles s o k m, estimate.
  function byte2({ ext = 0, opens = 1, closes = 1, roles = "sokm", est = 0 }) {
    const r = k => (roles.includes(k) ? 1 : 0);
    return (ext ? 1 : 0) << 7 | opens << 6 | closes << 5 | r("s") << 4 | r("o") << 3 | r("k") << 2 | r("m") << 1 | (est ? 1 : 0);
  }

  // Compact text (T4c).
  function t4c({ c, opens = 1, closes = 1, roles = "sokm", est = 0, d = 0 }) {
    const f = fields(c);
    const s = REL[f.R] + (f.D ? "!" : "") + (f.F ? "+rep" : "") + (f.S ? "+res" : "") + (f.M ? "+pend" : "") + (f.O ? "+oth" : "");
    const ph = opens && closes ? "i" : opens ? "b" : closes ? "e" : "s";
    const rl = ["s", "o", "k", "m"].map(k => (roles.includes(k) ? k : "-")).join("");
    return `${s} ${ph} ${rl}${est ? " ~" : ""} d${d}`;
  }

  // Link contracts (design note §3.7, spec §5.5). Returns { x, ok, code, rule }.
  const ARROW = { cites: "↶", records: "⇜", actuates: "⇝", anticipates: "⇢", under: "⊣", retire: "⊗" };
  function checkLink(from, to, kind) {
    const x = from.c ^ to.c, fF = fields(from.c), fT = fields(to.c);
    switch (kind) {
      case "cites": {
        if (x & ~(1 | 8 | 16)) return { x, ok: false, code: 601, rule: "only dots 1, 4, 5 may differ" };
        if ((x & 16) && !(fT.M === 1 && fF.M === 0)) return { x, ok: false, code: 601, rule: "dot 5 may only be removed (pending → committed)" };
        const pair = !(from.opens && from.closes) && from.closes && !from.opens;
        if (pair && x !== 0) return { x, ok: false, code: 603, rule: "an end cites its begin with the same c" };
        return { x, ok: true, rule: x === 0 ? "same position: an end citing its begin" : "only dots 1, 4, 5 differ" };
      }
      case "retire":      return { x, ok: x === 0 && (fT.M === 1 || (to.opens && !to.closes)), code: 601, rule: "same position as the open item it closes" };
      case "records":     return { x, ok: fT.F === 1 && fF.F === 0 && fT.R === fF.R && fT.S === fF.S, code: 610, rule: "dot 7 flips reported → enacted; R and S stay" };
      case "actuates":    return { x, ok: fT.F === 0 && fF.F === 1 && fT.R === fF.R && (fT.M === 1 || (to.opens && !to.closes)), code: 610, rule: "dot 7 flips enacted intent → reported outcome; R stays" };
      case "anticipates": return { x, ok: fF.M === 1, code: 610, rule: "the forecast carries dot 5" };
      case "under":       return { x, ok: fT.R === 2, code: 610, rule: "cites a may line; R may differ" };
    }
  }
  const BITS = [["F", 64], ["S", 32], ["M", 16], ["O", 8], ["R", 6], ["D", 1]];
  const maskWords = x => BITS.filter(([, w]) => x & w).map(([n]) => n).join(" + ") || "none";

  // A drawn cell: raised dots in ink (or accent), unraised as faint rings, columns lightly tinted.
  const SVGNS = "http://www.w3.org/2000/svg";
  const POS = { 1: [0, 0], 2: [0, 1], 3: [0, 2], 7: [0, 3], 4: [1, 0], 5: [1, 1], 6: [1, 2], 8: [1, 3] };
  function cell(byte, o = {}) {
    const p = o.pitch ?? 3, r = o.r ?? p * 0.32, pad = p * 0.55, w = pad * 2 + p, h = pad * 2 + p * 3;
    const s = document.createElementNS(SVGNS, "svg");
    s.setAttribute("width", w + "mm"); s.setAttribute("height", h + "mm"); s.setAttribute("viewBox", `0 0 ${w} ${h}`);
    s.setAttribute("role", "img"); s.setAttribute("aria-label", `cell ${byte}: ${br(byte)}`);
    if (o.tint !== false) [["var(--tintL)", 0], ["var(--tintR)", w / 2]].forEach(([fill, x]) => {
      const rc = document.createElementNS(SVGNS, "rect");
      rc.setAttribute("x", x); rc.setAttribute("y", 0); rc.setAttribute("width", w / 2); rc.setAttribute("height", h); rc.setAttribute("fill", fill); s.appendChild(rc);
    });
    for (let k = 1; k <= 8; k++) {
      const [cx, cy] = POS[k], on = (byte >> (k - 1)) & 1, c = document.createElementNS(SVGNS, "circle");
      c.setAttribute("cx", pad + cx * p); c.setAttribute("cy", pad + cy * p);
      const hi = o.highlight?.includes(k);
      if (on) { c.setAttribute("r", r); c.setAttribute("fill", (o.accent || hi) ? "var(--move)" : "var(--ink)"); }
      else if (o.rings !== false) { c.setAttribute("r", r * 0.62); c.setAttribute("fill", "none"); c.setAttribute("stroke", "var(--ring)"); c.setAttribute("stroke-width", r * 0.24); }
      s.appendChild(c);
    }
    return s;
  }

  const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };

  return { OPS, STRUCK, REL, fields, br, setA, byte2, t4c, ARROW, checkLink, maskWords, cell, el };
})();
