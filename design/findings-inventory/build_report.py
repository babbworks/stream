#!/usr/bin/env python3
"""Generate naming-resolutions.csv and milestone-report.pdf from milestone-report.md.

PDF: deterministic stdlib writer. Tinted commentary callouts (GitHub alert
kinds NOTE/TIP/IMPORTANT/WARNING/CAUTION), shaded tables, contents page with
page numbers, running header/footer. Opinionated report; recommendations
are proposals, not adopted spec."""
import csv, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]

# --- naming resolutions (unchanged logic) ---
OVERRIDE = {16: ('PREPARE', 'attempt1 clearer than NEST for pending enclosure'),
            17: ('DUE', 'attempt1 clearer; M1D1 unreachable, carry marked'),
            48: ('WAKE', 'attempt1 clearer than REHEARSE for operation begin-shape'),
            125: ('DELEGATE', 'attempt1 without _EVENT suffix; verb not event noun'),
            117: ('SELF_REVOKE', 'proposed; ACCESS pending reported own-access reversal, M1D1 unreachable, carry explicitly open')}
rows = list(csv.DictReader(open(ROOT / 'design/verb-table/verb-table-draft.csv')))
out = []
for r in rows:
    if r['agreement'] == 'agree':
        continue
    c = int(r['c'])
    if c in OVERRIDE:
        prop, why = OVERRIDE[c]
    elif r['agreement'] == 'attempt1_open_attempt2_labelled':
        prop, why = r['attempt2_name'], 'accept attempt2; attempt1 open, no contest'
    else:
        prop, why = r['attempt2_name'], 'attempt2 stronger proposal; stem-consistent'
    out.append({'c': c, 'stem': r['stem'], 'agreement': r['agreement'],
                'attempt1_name': r['attempt1_name'], 'attempt2_name': r['attempt2_name'],
                'proposed_resolution': prop, 'rationale': why,
                'status': 'open-carried' if c == 117 else 'proposed-at-affirmation-end'})
with open(HERE / 'naming-resolutions.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)

# --- parse markdown into blocks ---
# block kinds: title, h2, h3, p, bullet, table, callout, toc, hr
def clean(s):
    s = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)   # links -> text
    s = s.replace('**', '').replace('`', '')
    s = re.sub(r'(?<!\w)\*([^*]+)\*(?!\w)', r'\1', s)
    return s.strip()

md = (HERE / 'milestone-report.md').read_text()
blocks = []
lines = md.splitlines()
i = 0
while i < len(lines):
    raw = lines[i]
    if raw.startswith('# '):
        blocks.append(('title', clean(raw[2:]))); i += 1
    elif raw.startswith('## '):
        title = clean(raw[3:])
        if title == 'Contents':
            blocks.append(('toc', None))
            i += 1
            while i < len(lines) and not lines[i].startswith('## '):
                i += 1
        else:
            blocks.append(('h2', title)); i += 1
    elif raw.startswith('### '):
        blocks.append(('h3', clean(raw[4:]))); i += 1
    elif raw.strip() == '---':
        blocks.append(('hr', None)); i += 1
    elif raw.startswith('> [!'):
        kind = re.match(r'> \[!(\w+)\]', raw).group(1)
        i += 1
        paras, cur = [], []
        while i < len(lines) and lines[i].startswith('>'):
            t = lines[i][1:].strip()
            if t:
                cur.append(t)
            elif cur:
                paras.append(' '.join(cur)); cur = []
            i += 1
        if cur:
            paras.append(' '.join(cur))
        blocks.append(('callout', (kind, [clean(p) for p in paras])))
    elif raw.startswith('|'):
        tbl = []
        while i < len(lines) and lines[i].startswith('|'):
            cells = [clean(c) for c in lines[i].strip().strip('|').split('|')]
            if not all(re.fullmatch(r':?-+:?', c or '-') for c in cells):
                tbl.append(cells)
            i += 1
        if tbl:
            blocks.append(('table', tbl))
    elif raw.startswith('- '):
        cur = [raw[2:].strip()]; i += 1
        while i < len(lines) and lines[i].startswith('  ') and lines[i].strip():
            cur.append(lines[i].strip()); i += 1
        blocks.append(('bullet', clean(' '.join(cur))))
    elif raw.strip():
        cur = [raw.strip()]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(
                r'(#|##|###|>|\||- |---)', lines[i]):
            cur.append(lines[i].strip()); i += 1
        blocks.append(('p', clean(' '.join(cur))))
    else:
        i += 1

# appendix naming tables (as in original PDF)
contested = [r for r in out if r['agreement'] != 'attempt1_open_attempt2_labelled']
acc = [r for r in out if r['agreement'] == 'attempt1_open_attempt2_labelled']
blocks.append(('h2', 'Appendix table — contested naming resolutions (37 + c117)'))
blocks.append(('table', [['c', 'Stem', 'Attempt 1', 'Attempt 2', 'Proposed']] +
               [[str(r['c']), r['stem'], r['attempt1_name'] or '-',
                 r['attempt2_name'] or '-', r['proposed_resolution']] for r in contested]))
blocks.append(('h3', 'Rationales'))
for r in contested:
    blocks.append(('bullet', f"c{r['c']} {r['proposed_resolution']}: {r['rationale']}"))
blocks.append(('h2', 'Attempt1-open accepted attempt2 (41)'))
blocks.append(('p', ', '.join(f"c{r['c']} {r['proposed_resolution']}" for r in acc)))

# --- layout ---
PAGE_W, PAGE_H, MARGIN = 612, 792, 54
CONTENT_W = PAGE_W - 2 * MARGIN
TOP, BOTTOM = PAGE_H - 64, 58

CALLOUT = {  # kind: (tint, bar, label)
    'NOTE':      ((0.90, 0.94, 0.99), (0.15, 0.40, 0.75), 'NOTE'),
    'TIP':       ((0.90, 0.97, 0.91), (0.13, 0.55, 0.28), 'RECOMMENDATION / TIP'),
    'IMPORTANT': ((0.95, 0.91, 0.99), (0.45, 0.25, 0.75), 'IMPORTANT'),
    'WARNING':   ((0.99, 0.95, 0.85), (0.80, 0.55, 0.05), 'WARNING / COMPROMISE'),
    'CAUTION':   ((0.99, 0.90, 0.90), (0.75, 0.20, 0.20), 'CAUTION'),
}
INK = (0.13, 0.15, 0.18)
SLATE = (0.25, 0.32, 0.42)
RULE = (0.75, 0.79, 0.84)

def text_w(s, size, bold=False):
    w = 0.0
    for ch in s:
        if ch in " ilj.,:;'!|()[]":
            f = 0.30
        elif ch in 'mwMW':
            f = 0.88
        elif ch.isupper() or ch.isdigit():
            f = 0.64
        elif ch in '-/':
            f = 0.36
        else:
            f = 0.50
        w += f * size
    return w * (1.04 if bold else 1.0)

def wrap(s, width, size, bold=False):
    words, out_lines, cur = s.split(), [], ''
    for word in words:
        trial = f'{cur} {word}'.strip()
        if cur and text_w(trial, size, bold) > width:
            out_lines.append(cur); cur = word
        else:
            cur = trial
    if cur:
        out_lines.append(cur)
    return out_lines or ['']

def layout(toc_pages):
    """Return (pages, h2_pages). Each page: list of draw ops."""
    pages, ops, y = [], [], TOP
    h2_pages = {}

    def new_page():
        nonlocal ops, y
        pages.append(ops); ops = []; y = TOP

    def need(height):
        if y - height < BOTTOM:
            new_page()

    def text(x, yy, s, size, bold=False, color=INK):
        ops.append(('text', x, yy, s, size, bold, color))

    def rect(x, yy, w, h, color):
        ops.append(('rect', x, yy, w, h, color))

    for kind, data in blocks:
        if kind == 'title':
            ls = wrap(data, CONTENT_W - 28, 21, bold=True)
            h = len(ls) * 26 + 30
            need(h)
            rect(MARGIN, y - h, CONTENT_W, h, (0.16, 0.23, 0.36))
            rect(MARGIN, y - h, 5, h, (0.85, 0.65, 0.20))
            yy = y - 34
            for ln in ls:
                text(MARGIN + 18, yy, ln, 21, True, (1, 1, 1)); yy -= 26
            y -= h + 16
        elif kind == 'toc':
            new_page()
            text(MARGIN, y, 'Contents', 17, True, SLATE); y -= 12
            rect(MARGIN, y, CONTENT_W, 1.2, RULE); y -= 26
            for k2, d2 in blocks:
                if k2 != 'h2':
                    continue
                pg = toc_pages.get(d2, '')
                text(MARGIN + 6, y, d2, 10.5)
                if pg:
                    text(PAGE_W - MARGIN - 18, y, str(pg), 10.5, True, SLATE)
                y -= 19
            y -= 10
            note = ('Tinted blocks: blue = commentary, green = recommendation, '
                    'purple = important, amber = compromise/warning, red = caution. '
                    'Recommendations are proposals, not adopted spec.')
            for ln in wrap(note, CONTENT_W - 20, 9.5):
                text(MARGIN + 6, y, ln, 9.5, False, SLATE); y -= 14
            new_page()
        elif kind == 'h2':
            need(90)
            h2_pages[data] = len(pages) + 1
            y -= 8
            for ln in wrap(data, CONTENT_W, 15, bold=True):
                text(MARGIN, y, ln, 15, True, SLATE); y -= 19
            rect(MARGIN, y + 6, CONTENT_W, 1.2, RULE); y -= 10
        elif kind == 'h3':
            need(56)
            y -= 4
            for ln in wrap(data, CONTENT_W, 11.5, bold=True):
                text(MARGIN, y, ln, 11.5, True, SLATE); y -= 15
            y -= 2
        elif kind == 'hr':
            y -= 6
        elif kind == 'p':
            for ln in wrap(data, CONTENT_W, 10):
                need(15); text(MARGIN, y, ln, 10); y -= 14.5
            y -= 6
        elif kind == 'bullet':
            ls = wrap(data, CONTENT_W - 18, 10)
            for j, ln in enumerate(ls):
                need(15)
                if j == 0:
                    text(MARGIN + 4, y, '–', 10, True, SLATE)
                text(MARGIN + 18, y, ln, 10); y -= 14.5
            y -= 2
        elif kind == 'callout':
            ckind, paras = data
            tint, bar, label = CALLOUT[ckind]
            wrapped = [wrap(p, CONTENT_W - 30, 9.5) for p in paras]
            h = 22 + sum(len(w) * 13.5 + 5 for w in wrapped) + 6
            need(h)
            rect(MARGIN, y - h + 12, CONTENT_W, h, tint)
            rect(MARGIN, y - h + 12, 4, h, bar)
            text(MARGIN + 14, y, label, 8, True, bar)
            yy = y - 16
            for w in wrapped:
                for ln in w:
                    text(MARGIN + 14, yy, ln, 9.5); yy -= 13.5
                yy -= 5
            y -= h + 4
        elif kind == 'table':
            tbl = data
            ncol = max(len(r) for r in tbl)
            weights = []
            for c in range(ncol):
                mx = max((len(r[c]) if c < len(r) else 0) for r in tbl)
                weights.append(max(6, min(mx, 60)) ** 0.62)
            total = sum(weights)
            widths = [CONTENT_W * w / total for w in weights]
            for ri, row in enumerate(tbl):
                cells = [wrap(row[c] if c < len(row) else '', widths[c] - 12,
                              8.5, bold=(ri == 0)) for c in range(ncol)]
                rh = max(len(c) for c in cells) * 11.5 + 7
                if y - rh < BOTTOM:
                    new_page()
                    if ri > 0:  # repeat header
                        hdr = [wrap(tbl[0][c], widths[c] - 12, 8.5, bold=True)
                               for c in range(ncol)]
                        hh = max(len(c) for c in hdr) * 11.5 + 7
                        rect(MARGIN, y - hh + 10, CONTENT_W, hh, SLATE)
                        x = MARGIN
                        for c in range(ncol):
                            yy = y
                            for ln in hdr[c]:
                                text(x + 6, yy, ln, 8.5, True, (1, 1, 1)); yy -= 11.5
                            x += widths[c]
                        y -= hh
                if ri == 0:
                    rect(MARGIN, y - rh + 10, CONTENT_W, rh, SLATE)
                elif ri % 2 == 0:
                    rect(MARGIN, y - rh + 10, CONTENT_W, rh, (0.95, 0.96, 0.97))
                x = MARGIN
                for c in range(ncol):
                    yy = y
                    for ln in cells[c]:
                        text(x + 6, yy, ln, 8.5, ri == 0,
                             (1, 1, 1) if ri == 0 else INK)
                        yy -= 11.5
                    x += widths[c]
                y -= rh
            y -= 10
    pages.append(ops)
    return pages, h2_pages

pages, toc_pages = layout({})
pages, toc_pages2 = layout(toc_pages)
assert toc_pages == toc_pages2, 'TOC pagination unstable'

# --- write PDF ---
def esc(s):
    s = s.replace('−', '-')
    b = s.encode('cp1252', 'replace')
    out_b = bytearray()
    for byte in b:
        if byte in b'()\\':
            out_b += b'\\' + bytes([byte])
        elif 32 <= byte < 127:
            out_b.append(byte)
        else:
            out_b += ('\\%03o' % byte).encode()
    return out_b.decode('ascii')

objs = []
def obj(body):
    objs.append(body if isinstance(body, bytes) else body.encode('latin-1', 'replace'))
    return len(objs)

font = obj('<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>')
fontb = obj('<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>')
page_ids = []
for pno, pg in enumerate(pages, 1):
    stream = []
    # header/footer
    stream.append(f"0.45 0.50 0.58 rg BT /F1 8 Tf {MARGIN} {PAGE_H-40} Td "
                  f"(STREAM milestone report -- 2026-12-12) Tj ET")
    stream.append(f"0.75 0.79 0.84 rg {MARGIN} {PAGE_H-46} {CONTENT_W} 0.7 re f")
    stream.append(f"0.45 0.50 0.58 rg BT /F1 8.5 Tf {PAGE_W//2-4} 36 Td ({pno}) Tj ET")
    for op in pg:
        if op[0] == 'rect':
            _, x, yy, w, h, (r, g, b) = op
            stream.append(f'{r:.3f} {g:.3f} {b:.3f} rg {x:.1f} {yy:.1f} {w:.1f} {h:.1f} re f')
        else:
            _, x, yy, s, size, bold, (r, g, b) = op
            f = 'F2' if bold else 'F1'
            stream.append(f'{r:.3f} {g:.3f} {b:.3f} rg BT /{f} {size} Tf '
                          f'{x:.1f} {yy:.1f} Td ({esc(s)}) Tj ET')
    data = '\n'.join(stream).encode('latin-1', 'replace')
    cid = obj(b'<< /Length ' + str(len(data)).encode() + b' >>\nstream\n' + data + b'\nendstream')
    page_ids.append(obj(f'<< /Type /Page /Parent PAGES /MediaBox [0 0 {PAGE_W} {PAGE_H}] '
                        f'/Resources << /Font << /F1 {font} 0 R /F2 {fontb} 0 R >> >> '
                        f'/Contents {cid} 0 R >>'))
pages_id = obj('<< /Type /Pages /Kids [' + ' '.join(f'{i} 0 R' for i in page_ids) +
               f'] /Count {len(page_ids)} >>')
objs = [o.replace(b'PAGES', str(pages_id).encode()) for o in objs]
catalog = obj(f'<< /Type /Catalog /Pages {pages_id} 0 R >>')
outpdf = bytearray(b'%PDF-1.4\n'); offsets = []
for i, body in enumerate(objs, 1):
    offsets.append(len(outpdf)); outpdf += f'{i} 0 obj\n'.encode() + body + b'\nendobj\n'
xref = len(outpdf)
outpdf += f'xref\n0 {len(objs)+1}\n0000000000 65535 f \n'.encode()
for o in offsets:
    outpdf += f'{o:010d} 00000 n \n'.encode()
outpdf += (f'trailer\n<< /Size {len(objs)+1} /Root {catalog} 0 R >>\n'
           f'startxref\n{xref}\n%%EOF\n').encode()
(HERE / 'milestone-report.pdf').write_bytes(outpdf)
print('naming rows', len(out), 'contested', sum(r['agreement'] == 'disagree' for r in out),
      'attempt1_open', len(acc), 'pdf pages', len(pages), 'bytes', len(outpdf))
