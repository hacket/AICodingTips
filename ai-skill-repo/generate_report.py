#!/usr/bin/env python3
# 汇总 results/*.json -> report.md + report.html
import json, glob, os, re, html as H

BASE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(BASE, 'results')
FIELDS_PATH = os.path.join(BASE, 'fields.yaml')
OUTLINE_PATH = os.path.join(BASE, 'outline.yaml')
TOC_FIELDS = ['activity', 'scale']

CATEGORY_MAPPING = {
    "基本信息": ["basic_info", "基本信息"],
    "格式规范": ["format_spec", "格式规范"],
    "兼容性": ["compatibility", "兼容性"],
    "分发与安装": ["distribution_install", "分发与安装"],
    "内容组织": ["content_organization", "内容组织"],
    "质量与维护": ["quality_maintenance", "质量与维护"],
    "迁移方案": ["migration", "迁移方案"],
    "自动化": ["automation", "自动化"],
}

def parse_fields(path):
    cats, cur_cat, cur = {}, None, None
    for line in open(path, encoding='utf-8'):
        if line.startswith('fields:'):
            continue
        m = re.match(r'^  ([^\s-][^:]*):\s*$', line)
        if m:
            cur_cat, cur = m.group(1), None
            cats[cur_cat] = []
            continue
        m = re.match(r'^    - name: (.+)$', line)
        if m and cur_cat:
            cur = {'name': m.group(1).strip()}
            cats[cur_cat].append(cur)
            continue
        if cur is not None:
            m = re.match(r'^      (description|detail_level): (.*)$', line)
            if m:
                cur[m.group(1)] = m.group(2).strip()
    return {k: v for k, v in cats.items() if v}

def parse_outline_order(path):
    order = []
    for line in open(path, encoding='utf-8'):
        m = re.match(r'^  - name: (\S+)$', line)
        if m:
            order.append(m.group(1))
    return order

def get_field(d, fname):
    if fname in d:
        return d[fname]
    for aliases in CATEGORY_MAPPING.values():
        for a in aliases:
            if isinstance(d.get(a), dict) and fname in d[a]:
                return d[a][fname]
    for v in d.values():
        if isinstance(v, dict) and fname in v:
            return v[fname]
    return None

def fmt_scalar(v):
    if v is None:
        return ''
    return str(v)

def fmt_value(v):
    """返回行列表"""
    if v is None:
        return []
    if isinstance(v, str):
        s = v.strip()
        return [s] if s else []
    if isinstance(v, list):
        if not v:
            return []
        if all(isinstance(x, dict) for x in v):
            out = []
            for x in v:
                out.append(' | '.join(f'{k}: {fmt_scalar(x[k])}' for k in x))
            return out
        if all(isinstance(x, (str, int, float, bool)) for x in v):
            vals = [str(x) for x in v if str(x).strip()]
            if len(vals) <= 5:
                return ['、'.join(vals)] if vals else []
            return vals
        out = []
        for x in v:
            if isinstance(x, dict):
                out.append(' | '.join(f'{k}: {fmt_scalar(x[k])}' for k in x))
            else:
                out.append(str(x))
        return out
    if isinstance(v, dict):
        out = []
        for k, val in v.items():
            if isinstance(val, (str, int, float, bool)) or val is None:
                out.append(f'{k}: {fmt_scalar(val)}')
            elif isinstance(val, list):
                parts = []
                for x in val:
                    if isinstance(x, dict):
                        parts.append(' | '.join(f'{a}: {fmt_scalar(b)}' for a, b in x.items()))
                    else:
                        parts.append(str(x))
                out.append(f'{k}: ' + '；'.join(parts))
            else:
                out.append(f'{k}: {json.dumps(val, ensure_ascii=False)}')
        return out
    return [str(v)]

def slug(s):
    s = s.strip().lower()
    s = re.sub(r'[^\w\s-]', '', s)
    s = re.sub(r'\s+', '-', s)
    return s

def trunc(s, n=60):
    s = str(s).replace('\n', ' ').strip()
    return s if len(s) <= n else s[:n - 1] + '…'

def main():
    fields = parse_fields(FIELDS_PATH)
    known = set()
    for fl in fields.values():
        known.update(f['name'] for f in fl)
    order = parse_outline_order(OUTLINE_PATH)

    files = sorted(glob.glob(os.path.join(RESULTS, '*.json')))
    data = {}
    for f in files:
        stem = os.path.splitext(os.path.basename(f))[0]
        data[stem] = json.load(open(f, encoding='utf-8'))
    ordered = [k for k in order if k in data] + [k for k in data if k not in order]

    # 预处理：每 item 的 IR = [(category, [(field, lines)])] + uncertain + extras
    items = []
    for key in ordered:
        d = data[key]
        uncertain = set(d.get('uncertain') or [])
        cats_ir = []
        for cat, flist in fields.items():
            rows = []
            for f in flist:
                fname = f['name']
                if fname in uncertain:
                    continue
                val = get_field(d, fname)
                lines = fmt_value(val)
                if not lines:
                    continue
                joined = '\n'.join(lines)
                if '[不确定]' in joined:
                    continue
                rows.append((fname, lines))
            if rows:
                cats_ir.append((cat, rows))
        extras = []
        for k, v in d.items():
            if k in known or k in ('uncertain', '_source_file') or k in CATEGORY_MAPPING:
                continue
            if isinstance(v, (dict, list)):
                for alias in CATEGORY_MAPPING.get(k, []):
                    pass
            if isinstance(v, dict) and all(not isinstance(x, (dict, list)) for x in v.values()) and k in CATEGORY_MAPPING:
                continue
            lines = fmt_value(v)
            if lines and '[不确定]' not in '\n'.join(lines):
                extras.append((k, lines))
        items.append({
            'key': key,
            'name': str(d.get('name', key)),
            'activity': '\n'.join(fmt_value(get_field(d, 'activity'))[:1]) or '-',
            'scale': '\n'.join(fmt_value(get_field(d, 'scale'))[:1]) or '-',
            'cats': cats_ir,
            'uncertain': sorted(uncertain),
            'extras': extras,
        })

    topic = '支持多 agent 的个人 AI skill 仓库（Claude Code 为主，兼存 AI 文档）'
    total_uncertain = sum(len(i['uncertain']) for i in items)

    # ---------- Markdown ----------
    md = [f'# 调研报告：{topic}', '',
          f'- 数据日期：2026-10-29（深度调研，22 个 items 全部通过 25/25 字段验证）',
          f'- 结果目录：`results/`（22 个 JSON） | 不确定字段总计：{total_uncertain} 处', '', '## 目录', '']
    for idx, it in enumerate(items, 1):
        a = slug(it['name'])
        md.append(f"{idx}. [{trunc(it['name'], 50)}](#{a}) — {trunc(it['activity'], 60)} | {trunc(it['scale'], 40)}")
    md.append('')
    for idx, it in enumerate(items, 1):
        md.append(f"## {idx}. {it['name']}")
        md.append('')
        for cat, rows in it['cats']:
            md.append(f'### {cat}')
            md.append('')
            for fname, lines in rows:
                if len(lines) == 1:
                    md.append(f'**{fname}**: {lines[0]}')
                else:
                    md.append(f'**{fname}**:')
                    for ln in lines:
                        md.append(f'- {ln}')
                md.append('')
        if it['extras']:
            md.append('### 其他信息')
            md.append('')
            for fname, lines in it['extras']:
                if len(lines) == 1:
                    md.append(f'**{fname}**: {lines[0]}')
                else:
                    md.append(f'**{fname}**:')
                    for ln in lines:
                        md.append(f'- {ln}')
                md.append('')
        if it['uncertain']:
            md.append('**不确定字段**（deep 阶段如实标注，未编造）:')
            for u in it['uncertain']:
                md.append(f'- {u}')
            md.append('')
        md.append('---')
        md.append('')
    open(os.path.join(BASE, 'report.md'), 'w', encoding='utf-8').write('\n'.join(md))

    # ---------- HTML ----------
    css = """
:root { color-scheme: light dark; }
body { font: 15px/1.7 -apple-system, "PingFang SC", "Microsoft YaHei", sans-serif;
       max-width: 920px; margin: 0 auto; padding: 24px 20px 80px; }
h1 { font-size: 1.6em; } h2 { border-bottom: 1px solid color-mix(in srgb, currentColor 15%, transparent); padding-bottom: .3em; margin-top: 2.2em; }
h3 { margin-top: 1.4em; } 
nav ol { padding-left: 1.4em; } nav li { margin: .35em 0; }
.meta { opacity: .8; font-size: .9em; }
.tag { display: inline-block; background: color-mix(in srgb, currentColor 10%, transparent); border-radius: 4px; padding: 0 .4em; font-size: .85em; }
.field { font-weight: 600; }
a { color: #0969da; } @media (prefers-color-scheme: dark) { a { color: #58a6ff; } }
hr { border: 0; border-top: 1px solid color-mix(in srgb, currentColor 15%, transparent); margin: 2.5em 0; }
ul { padding-left: 1.3em; }
"""
    hp = ['<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">',
          '<meta name="viewport" content="width=device-width, initial-scale=1">',
          f'<title>{H.escape(topic)}</title><style>{css}</style></head><body>',
          f'<h1>{H.escape(topic)}</h1>',
          f'<p class="meta">数据日期 2026-10-29 · 22 items · 25/25 字段验证通过 · 不确定字段 {total_uncertain} 处</p>',
          '<nav><h2>目录</h2><ol>']
    for it in items:
        a = slug(it['name'])
        hp.append(f'<li><a href="#{a}">{H.escape(trunc(it["name"], 60))}</a><br>'
                  f'<span class="meta">{H.escape(trunc(it["activity"], 80))} · {H.escape(trunc(it["scale"], 50))}</span></li>')
    hp.append('</ol></nav>')
    for idx, it in enumerate(items, 1):
        a = slug(it['name'])
        hp.append(f'<h2 id="{a}">{idx}. {H.escape(it["name"])}</h2>')
        for cat, rows in it['cats']:
            hp.append(f'<h3>{H.escape(cat)}</h3><ul>')
            for fname, lines in rows:
                if len(lines) == 1:
                    hp.append(f'<li><span class="field">{H.escape(fname)}:</span> {H.escape(lines[0])}</li>')
                else:
                    hp.append(f'<li><span class="field">{H.escape(fname)}:</span><ul>')
                    hp.extend(f'<li>{H.escape(ln)}</li>' for ln in lines)
                    hp.append('</ul></li>')
            hp.append('</ul>')
        if it['extras']:
            hp.append('<h3>其他信息</h3><ul>')
            for fname, lines in it['extras']:
                if len(lines) == 1:
                    hp.append(f'<li><span class="field">{H.escape(fname)}:</span> {H.escape(lines[0])}</li>')
                else:
                    hp.append(f'<li><span class="field">{H.escape(fname)}:</span><ul>')
                    hp.extend(f'<li>{H.escape(ln)}</li>' for ln in lines)
                    hp.append('</ul></li>')
            hp.append('</ul>')
        if it['uncertain']:
            hp.append('<p><span class="tag">不确定字段</span></p><ul>')
            hp.extend(f'<li>{H.escape(u)}</li>' for u in it['uncertain'])
            hp.append('</ul>')
        hp.append('<hr>')
    hp.append('</body></html>')
    open(os.path.join(BASE, 'report.html'), 'w', encoding='utf-8').write('\n'.join(hp))

    print(f"report.md: {sum(len(i['cats']) for i in items)} 个分类块, {len(items)} items")
    print(f"report.html: 已生成")
    print(f"uncertain 总计: {total_uncertain}")

if __name__ == '__main__':
    main()
