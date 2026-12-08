"""Build an Exercise Booklet .docx from the Epic Training Exercise Booklet template XML.

Usage: python3 -I build_booklet.py <template_unzipped_dir> <out_docx> <config.py> [pages.json]

Config (see guides/*booklet*.py) defines COURSE, APP, AUD, LINKS {rId: url}, CONTENT.
Content kinds:
  h1 h2 h3        headings (h1 starts a new page; add 'nobreak' as third item to skip that, used for the first one)
  p               plain paragraph
  step            numbered step (a new list restarts at 1 after a heading, scenario box or plain paragraph)
  sub             lettered sub-step under a step
  detail          bullet under a step (template numId 4)
  bullet          standalone bullet (not under a step)
  shot / shot0    yellow placeholder paragraph, indented under a step / flush left
  note            callout box with the template's icon; extra bullet lines follow "\n- "
  scenario        ('scenario', name, text, [details]) one-cell box with the template's person icon
  check           ('check', line, [bullets]) CHECK YOUR WORK block
  checkbox        login-page checkbox bullet
  takeaway / resource / review_q / ans_q / ans_a   Review this Topic, Key Takeaways, Review Questions and Answer Key lines
Inline markup: **bold**, __italic__, \\* (literal asterisk), [[yellow marker]], ((purple blank for Epic)), {{link:rId|text}}.
"""
import json, os, re, shutil, sys, zipfile, random

SRC, OUT, CONFIG = sys.argv[1], sys.argv[2], sys.argv[3]
PAGES = sys.argv[4] if len(sys.argv) > 4 else 'none'
pages = json.load(open(PAGES)) if PAGES != 'none' and os.path.exists(PAGES) else {}
cfg = {}
exec(open(CONFIG, encoding='utf8').read(), cfg)
COURSE, APP, AUD, LINKS, CONTENT = (cfg[k] for k in ('COURSE', 'APP', 'AUD', 'LINKS', 'CONTENT'))
HEADER_TITLE = COURSE + ' Exercise Booklet'

PURPLE = 'C3A6F0'
BLANK = '[' + ' ' * 6 + ']'
SHD = '<w:shd w:val="clear" w:color="auto" w:fill="%s"/>' % PURPLE


def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def blank_run(rpr=''):
    return '<w:r><w:rPr>%s%s</w:rPr><w:t xml:space="preserve">%s</w:t></w:r>' % (rpr, SHD, BLANK)


def yellow_run(label, rpr=''):
    return '<w:r><w:rPr>%s<w:highlight w:val="yellow"/></w:rPr><w:t xml:space="preserve">%s</w:t></w:r>' % (rpr, esc('[' + label.replace('\x01', '*') + ']'))


def runs(text, base_rpr=''):
    out = []
    text = text.replace('\\*', '\x01')
    for part in re.split(r'(\[\[.*?\]\]|\(\(blank\)\)|\{\{link:.*?\}\})', text):
        if not part:
            continue
        if part.startswith('[['):
            out.append(yellow_run(part[2:-2], base_rpr)); continue
        if part == '((blank))':
            out.append(blank_run(base_rpr)); continue
        if part.startswith('{{link:'):
            rid, label = part[7:-2].split('|', 1)
            out.append('<w:hyperlink r:id="%s" w:history="1"><w:r><w:rPr><w:rStyle w:val="Hyperlink"/></w:rPr><w:t xml:space="preserve">%s</w:t></w:r></w:hyperlink>' % (rid, esc(label)))
            continue
        for i, seg in enumerate(part.split('**')):
            if not seg:
                continue
            b = '<w:b/><w:bCs/>' if i % 2 else ''
            for j, sub in enumerate(seg.split('__')):
                if not sub:
                    continue
                it = '<w:i/><w:iCs/>' if j % 2 else ''
                out.append('<w:r><w:rPr>%s%s%s</w:rPr><w:t xml:space="preserve">%s</w:t></w:r>' % (base_rpr, b, it, esc(sub).replace('\x01', '*')))
    return ''.join(out)


def heading_runs(text, base_rpr=''):
    out = []
    for part in re.split(r'(\[\[.*?\]\]|\(\(blank\)\))', text):
        if not part:
            continue
        if part == '((blank))':
            out.append(blank_run(base_rpr))
        elif part.startswith('[['):
            out.append(yellow_run(part[2:-2], base_rpr))
        else:
            out.append('<w:r>%s<w:t xml:space="preserve">%s</w:t></w:r>' % ('<w:rPr>%s</w:rPr>' % base_rpr if base_rpr else '', esc(part)))
    return ''.join(out)


def plain_h(text):
    return re.sub(r'\[\[(.*?)\]\]', r'[\1]', text.replace('((blank))', BLANK))


_bm = [100]
toc_entries = []


def heading(level, text, newpage=False):
    _bm[0] += 1
    name = '_Toc2414%05d' % _bm[0]
    toc_entries.append((level, text, name))
    return ('<w:p><w:pPr><w:pStyle w:val="Heading%d"/>%s</w:pPr><w:bookmarkStart w:id="%d" w:name="%s"/>%s<w:bookmarkEnd w:id="%d"/></w:p>'
            % (level, '<w:pageBreakBefore/>' if newpage else '', _bm[0], name, heading_runs(text), _bm[0]))


def para(text, ind=None, keep=False, after=None):
    ppr = ''
    if keep:
        ppr += '<w:keepNext/>'
    if after:
        ppr += '<w:spacing w:after="%d"/>' % after
    if ind:
        ppr += '<w:ind w:left="%d"/>' % ind
    return '<w:p>%s%s</w:p>' % ('<w:pPr>%s</w:pPr>' % ppr if ppr else '', runs(text))


def list_item(text, numid, ilvl=0, after=None, keep=False):
    ppr = '<w:pStyle w:val="ListParagraph"/>%s<w:numPr><w:ilvl w:val="%d"/><w:numId w:val="%d"/></w:numPr>%s' % (
        '<w:keepNext/>' if keep else '', ilvl, numid, '<w:spacing w:after="%d"/>' % after if after else '')
    return '<w:p><w:pPr>%s</w:pPr>%s</w:p>' % (ppr, runs(text))


nums = []
numid = [29]


def new_list():
    numid[0] += 1
    nums.append('<w:num w:numId="%d"><w:abstractNumId w:val="20"/><w:lvlOverride w:ilvl="0"><w:startOverride w:val="1"/></w:lvlOverride></w:num>' % numid[0])
    return numid[0]


# ------------------------------------------------------------ template pieces
d = open(os.path.join(SRC, 'word/document.xml'), encoding='utf8').read()
_id = [7000]


def unique(x):
    x = re.sub(r' w14:paraId="[^"]*"| w14:textId="[^"]*"', '', x)

    def docpr(m):
        _id[0] += 1
        return '<wp:docPr id="%d" name="Group %d"' % (_id[0], _id[0])
    x = re.sub(r'<wp:docPr id="\d+" name="[^"]*"', docpr, x)
    x = re.sub(r'wp14:anchorId="\w+"', lambda m: 'wp14:anchorId="%08X"' % random.randint(0x10000000, 0x7FFFFFFF), x)
    x = re.sub(r'wp14:editId="\w+"', lambda m: 'wp14:editId="%08X"' % random.randint(0x10000000, 0x7FFFFFFF), x)
    x = re.sub(r'relativeHeight="\d+"', lambda m: 'relativeHeight="%d"' % random.randint(251650000, 251999999), x)
    return x


tbls = re.findall(r'<w:tbl>.*?</w:tbl>', d, re.S)
# the cover table has no nested tables; find the callout box and the scenario box by content
NOTE_BOX = next(t for t in tbls if 'ListNumber2' in t and 'TipText' in t)
SCEN_BOX = next(t for t in tbls if 'TWBox' in t and 'Scenario for exercise' in t)


def note_box(text):
    lines = text.split('\n- ')
    t = NOTE_BOX
    i = t.index('<w:vAlign w:val="center"/>')
    s = t.index('<w:p>', i) if '<w:p>' in t[i:i + 200] else t.index('<w:p ', i)
    e = t.index('</w:p>', s) + 6
    ppr = re.search(r'<w:pPr>.*?</w:pPr>', t[s:e], re.S).group(0)
    ppr = re.sub(r'<w:rPr>.*?</w:rPr>', '', ppr)
    new = '<w:p>%s%s</w:p>' % (ppr, runs(lines[0], '<w:rStyle w:val="TipText"/>'))
    for extra in lines[1:]:
        new += ('<w:p><w:pPr><w:pStyle w:val="ListParagraph"/><w:numPr><w:ilvl w:val="0"/><w:numId w:val="4"/></w:numPr><w:spacing w:before="0" w:after="0"/></w:pPr>%s</w:p>'
                % runs(extra, '<w:rStyle w:val="TipText"/>'))
    t = t[:s] + new + t[e:]
    return unique(t)


def scenario_box(name, text, details):
    t = SCEN_BOX
    t = re.sub(r'<w:t>&lt;Name&gt;</w:t>', '<w:t>%s</w:t>' % esc(name), t)
    k = t.index('Scenario for exercise')
    s = max(t.rfind('<w:p>', 0, k), t.rfind('<w:p ', 0, k))
    e = t.index('</w:tc>', k)
    new = '<w:p>%s</w:p>' % runs(text)
    for dt in details or []:
        new += ('<w:p><w:pPr><w:pStyle w:val="ListParagraph"/><w:numPr><w:ilvl w:val="0"/><w:numId w:val="2"/></w:numPr></w:pPr>%s</w:p>' % runs(dt))
    return unique(t[:s] + new + t[e:])


def check_block(line, bullets):
    out = '<w:p><w:pPr><w:rPr><w:u w:val="single"/></w:rPr></w:pPr></w:p>'
    out += '<w:p><w:pPr><w:keepNext/></w:pPr><w:r><w:rPr><w:u w:val="single"/></w:rPr><w:t>CHECK YOUR WORK:</w:t></w:r></w:p>'
    out += '<w:p><w:pPr><w:keepNext/></w:pPr>%s</w:p>' % runs(line)
    for b in bullets:
        out += '<w:p><w:pPr><w:pStyle w:val="ListParagraph"/><w:numPr><w:ilvl w:val="0"/><w:numId w:val="5"/></w:numPr></w:pPr>%s</w:p>' % runs(b)
    return out


# ------------------------------------------------------------ body
body = []
cur = None


def is_list_kind(k):
    return k in ('step', 'sub', 'detail', 'shot', 'note')


for idx, item in enumerate(CONTENT):
    kind = item[0]
    nxt = CONTENT[idx + 1][0] if idx + 1 < len(CONTENT) else ''
    last_in_list = not is_list_kind(nxt)
    after = 200 if last_in_list else None
    if kind in ('h1', 'h2', 'h3'):
        flags = item[2:]
        body.append(heading(int(kind[1]), item[1], kind == 'h1' and 'nobreak' not in flags))
        cur = None
    elif kind == 'p':
        body.append(para(item[1], keep=nxt in ('scenario', 'shot0'), after=120))
        cur = None
    elif kind == 'scenario':
        body.append('<w:p/>')
        body.append(scenario_box(item[1], item[2], item[3] if len(item) > 3 else []))
        body.append('<w:p/>')
        cur = None
    elif kind == 'step':
        if cur is None:
            cur = new_list()
        body.append(list_item(item[1], cur, 0, after))
    elif kind == 'sub':
        body.append(list_item(item[1], cur, 1, after))
    elif kind == 'detail':
        body.append(list_item(item[1], 4, 0, after))
    elif kind == 'bullet':
        body.append(list_item(item[1], 14, 0, after))
    elif kind == 'shot':
        body.append(para(item[1], ind=720, after=after))
    elif kind == 'shot0':
        body.append(para(item[1]))
    elif kind == 'note':
        body.append('<w:p/>' if not body[-1].startswith('<w:p/>') else '')
        body.append(note_box(item[1]))
        body.append('<w:p/>')
    elif kind == 'check':
        body.append(check_block(item[1], item[2]))
        body.append('<w:p/>')
        cur = None
    elif kind == 'checkbox':
        body.append('<w:p><w:pPr><w:pStyle w:val="ListParagraph"/><w:numPr><w:ilvl w:val="0"/><w:numId w:val="23"/></w:numPr><w:spacing w:line="360" w:lineRule="auto"/></w:pPr>%s</w:p>' % runs(item[1]))
    elif kind == 'takeaway':
        body.append('<w:p><w:pPr><w:numPr><w:ilvl w:val="0"/><w:numId w:val="15"/></w:numPr></w:pPr>%s</w:p>' % runs(item[1]))
    elif kind == 'resource':
        body.append('<w:p><w:pPr><w:numPr><w:ilvl w:val="0"/><w:numId w:val="14"/></w:numPr></w:pPr>%s</w:p>' % runs(item[1]))
    elif kind == 'review_q':
        body.append('<w:p><w:pPr><w:numPr><w:ilvl w:val="0"/><w:numId w:val="16"/></w:numPr></w:pPr>%s<w:r><w:br/></w:r><w:r><w:br/><w:t>_________________________________</w:t></w:r></w:p>' % runs(item[1]))
    elif kind == 'ans_q':
        body.append('<w:p><w:pPr><w:pStyle w:val="ListParagraph"/><w:numPr><w:ilvl w:val="0"/><w:numId w:val="16"/></w:numPr></w:pPr>%s</w:p>' % runs(item[1]))
    elif kind == 'ans_a':
        body.append('<w:p><w:pPr><w:pStyle w:val="ListParagraph"/><w:numPr><w:ilvl w:val="1"/><w:numId w:val="18"/></w:numPr></w:pPr>%s</w:p>' % runs(item[1]))
    else:
        raise SystemExit('unknown kind ' + kind)

# ------------------------------------------------------------ TOC
def toc_para(level, text, bm, first, n):
    pg = str(pages.get(str(n), 1))
    ppr = ('<w:pPr><w:pStyle w:val="TOC%d"/><w:tabs><w:tab w:val="right" w:leader="dot" w:pos="9350"/></w:tabs>'
           '<w:rPr><w:noProof/><w:kern w:val="2"/><w:sz w:val="24"/><w:szCs w:val="24"/><w14:ligatures w14:val="standardContextual"/></w:rPr></w:pPr>') % level
    start = ''
    if first:
        start = ('<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> TOC \\o "1-3" \\h \\z \\u </w:instrText></w:r>'
                 '<w:r><w:fldChar w:fldCharType="separate"/></w:r>')
    nw = '<w:rPr><w:noProof/><w:webHidden/></w:rPr>'
    link = ('<w:hyperlink w:anchor="%s" w:history="1">%s<w:r>%s<w:tab/></w:r><w:r>%s<w:fldChar w:fldCharType="begin"/></w:r>'
            '<w:r>%s<w:instrText xml:space="preserve"> PAGEREF %s \\h </w:instrText></w:r><w:r>%s<w:fldChar w:fldCharType="separate"/></w:r>'
            '<w:r>%s<w:t>%s</w:t></w:r><w:r>%s<w:fldChar w:fldCharType="end"/></w:r></w:hyperlink>'
            ) % (bm, heading_runs(text, '<w:rStyle w:val="Hyperlink"/><w:noProof/>'), nw, nw, nw, bm, nw, nw, pg, nw)
    return '<w:p>%s%s%s</w:p>' % (ppr, start, link)


toc_xml = ''.join(toc_para(l, t, b, i == 0, i) for i, (l, t, b) in enumerate(toc_entries))

head_end = d.index('<w:body>') + len('<w:body>')
toc_heading_start = max(d.rfind('<w:p>', 0, d.index('TOCHeading')), d.rfind('<w:p ', 0, d.index('TOCHeading')))
toc_heading_end = d.index('</w:p>', toc_heading_start) + 6
front = d[head_end:toc_heading_end]
front = re.sub(r' w14:paraId="[^"]*"| w14:textId="[^"]*"', '', front)
# cover: purple blank for Epic, application, course title
m = re.search(r'<w:r( [^>]*)?>(<w:rPr>(?:(?!</w:rPr>).)*</w:rPr>)<w:t xml:space="preserve">Epic </w:t></w:r>', front, re.S)
assert m, 'cover Epic run not found'
rpr_inner = re.search(r'<w:rPr>(.*?)</w:rPr>', m.group(2), re.S).group(1)
front = front.replace(m.group(0), blank_run(rpr_inner) + '<w:r>%s<w:t xml:space="preserve"> </w:t></w:r>' % m.group(2))
assert '[Application]' in front and '[Course Title ] ' in front
front = front.replace('[Application]', esc(APP)).replace('[Course Title ] ', esc(COURSE) + ' ')
tail_fld_end = '<w:p><w:r><w:rPr><w:b/><w:bCs/><w:noProof/></w:rPr><w:fldChar w:fldCharType="end"/></w:r></w:p></w:sdtContent></w:sdt>'
spacer = '<w:p/><w:p><w:r><w:br/></w:r></w:p><w:p><w:r><w:br w:type="page"/></w:r></w:p>'
sect = re.search(r'<w:sectPr.*?</w:sectPr>', d, re.S).group(0)
doc = d[:head_end] + front + toc_xml + tail_fld_end + spacer + ''.join(body) + '<w:p/>' + sect + '</w:body></w:document>'

# ------------------------------------------------------------ package
work = OUT + '_build'
if os.path.exists(work):
    shutil.rmtree(work)
shutil.copytree(SRC, work)
open(os.path.join(work, 'word/document.xml'), 'w', encoding='utf8').write(doc)

p = os.path.join(work, 'word/numbering.xml')
n = open(p, encoding='utf8').read().replace('</w:numbering>', ''.join(nums) + '</w:numbering>')
open(p, 'w', encoding='utf8').write(n)

# header: brand word blank, title, application | audience
p = os.path.join(work, 'word/header1.xml')
h = open(p, encoding='utf8').read()
paras = re.findall(r'<w:p [^>]*>.*?</w:p>|<w:p>.*?</w:p>', h, re.S)


def set_text(par, text):
    rs = re.findall(r'<w:r[ >].*?</w:r>', par, re.S)
    start = par.index(rs[0]); end = par.index(rs[-1]) + len(rs[-1])
    rpr = re.search(r'<w:rPr>(.*?)</w:rPr>', rs[0], re.S)
    rpr = rpr.group(1) if rpr else ''
    return par[:start] + '<w:r>%s<w:t xml:space="preserve">%s</w:t></w:r>' % ('<w:rPr>%s</w:rPr>' % rpr if rpr else '', esc(text)) + par[end:]


h = h.replace(paras[1], set_text(paras[1], HEADER_TITLE))
h = h.replace(paras[2], set_text(paras[2], APP + ' | ' + AUD))
m = re.search(r'<w:r( [^>]*)?>(<w:rPr>(?:(?!</w:rPr>).)*</w:rPr>)<w:t>Epic</w:t></w:r>', h, re.S)
assert m, 'header brand run not found'
h = h.replace(m.group(0), m.group(0).replace('</w:rPr>', SHD + '</w:rPr>', 1).replace('<w:t>Epic</w:t>', '<w:t>%s</w:t>' % BLANK))
open(p, 'w', encoding='utf8').write(h)

p = os.path.join(work, 'docProps/core.xml')
c = open(p, encoding='utf8').read()
c = re.sub(r'<dc:title>.*?</dc:title>', '<dc:title>%s</dc:title>' % esc(HEADER_TITLE), c)
open(p, 'w', encoding='utf8').write(c)
p = os.path.join(work, 'docProps/app.xml')
c = open(p, encoding='utf8').read()
c = re.sub(r'<Template>.*?</Template>', '<Template>Normal.dotm</Template>', c)
c = c.replace('Epic Training Exercise Booklet', esc(HEADER_TITLE))
open(p, 'w', encoding='utf8').write(c)

p = os.path.join(work, 'word/_rels/document.xml.rels')
c = open(p, encoding='utf8').read()
c = re.sub(r'<Relationship Id="rId11"[^>]*/>', '', c)          # template sample link, no longer referenced
add = ''.join('<Relationship Id="%s" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink" Target="%s" TargetMode="External"/>' % (k, esc(v)) for k, v in LINKS.items())
c = c.replace('</Relationships>', add + '</Relationships>')
open(p, 'w', encoding='utf8').write(c)

if os.path.exists(OUT):
    os.remove(OUT)
z = zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED)
order = ['[Content_Types].xml'] + sorted(
    os.path.relpath(os.path.join(r, f), work) for r, _, fs in os.walk(work) for f in fs
    if os.path.relpath(os.path.join(r, f), work) != '[Content_Types].xml')
for rel in order:
    z.write(os.path.join(work, rel), rel)
z.close()
shutil.rmtree(work)
json.dump([plain_h(t) for _, t, _ in toc_entries], open(OUT + '.headings.json', 'w'))
print('built', OUT, 'headings:', len(toc_entries), 'lists:', len(nums))
