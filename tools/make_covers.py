"""Generate the project cover illustrations (assets/projects/*.svg).

Run from the repository root:  python tools/make_covers.py
Each cover is an original 800x360 SVG "screen" that illustrates one project.
"""
import math
import os
from xml.sax.saxutils import escape

W, H = 800, 360
OUT = os.path.join(os.path.dirname(__file__), '..', 'assets', 'projects')
SANS = "Inter, 'Segoe UI', Arial, sans-serif"
MONO = "'JetBrains Mono', Consolas, 'Courier New', monospace"

BLUE, CYAN, GREEN, AMBER, ORANGE = '#3b82f6', '#22d3ee', '#22c55e', '#f59e0b', '#f97316'
PURPLE, PINK, RED, SLATE, BRONZE, SILVER, GOLD = '#a78bfa', '#ec4899', '#ef4444', '#94a3b8', '#cd7f32', '#cbd5e1', '#facc15'


def t(x, y, s, size=13, fill='#e2e8f0', weight=400, anchor='start', mono=False, opacity=1):
    fam = MONO if mono else SANS
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" opacity="{opacity}">{escape(s)}</text>')


def rect(x, y, w, h, fill='none', stroke='none', rx=8, sw=1.2, opacity=1, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{sw}" opacity="{opacity}"{d}/>')


def node(x, y, w, h, label, color, sub=None, size=13, mono=False):
    out = [rect(x, y, w, h, fill=color, rx=9, opacity=0.16), rect(x, y, w, h, stroke=color, rx=9, sw=1.4)]
    cy = y + h / 2 + (size * 0.35 if not sub else -2)
    out.append(t(x + w / 2, cy, label, size, '#f8fafc', 600, 'middle', mono))
    if sub:
        out.append(t(x + w / 2, y + h / 2 + 14, sub, 10.5, color, 500, 'middle'))
    return ''.join(out)


def arrow(x1, y1, x2, y2, color='#64748b', curve=0):
    if curve:
        mx = (x1 + x2) / 2
        d = f'M{x1},{y1} C{mx},{y1} {mx},{y2} {x2},{y2}'
    else:
        d = f'M{x1},{y1} L{x2},{y2}'
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.6" marker-end="url(#ah)"/>'


def pill(x, y, label, color, size=10.5):
    w = len(label) * size * 0.62 + 16
    return rect(x, y, w, 20, fill=color, rx=10, opacity=0.18) + t(x + w / 2, y + 14, label, size, color, 600, 'middle')


def polyline(points, color, sw=2.2):
    pts = ' '.join(f'{x:.1f},{y:.1f}' for x, y in points)
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'


def area(points, base_y, color):
    pts = ' '.join(f'{x:.1f},{y:.1f}' for x, y in points)
    first, last = points[0], points[-1]
    return (f'<polygon points="{first[0]:.1f},{base_y} {pts} {last[0]:.1f},{base_y}" fill="{color}" opacity="0.18"/>'
            + polyline(points, color))


def frame(title, accent, body, tabs=None):
    grid = ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="#fff" stroke-opacity="0.025"/>' for x in range(0, W, 32))
    grid += ''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#fff" stroke-opacity="0.025"/>' for y in range(0, H, 32))
    tabs_svg = ''
    if tabs:
        x = 120
        for i, name in enumerate(tabs):
            w = len(name) * 6.6 + 22
            if i == 0:
                tabs_svg += rect(x, 26, w, 22, fill='#1e293b', rx=6)
            tabs_svg += t(x + w / 2, 41, name, 11, '#e2e8f0' if i == 0 else '#64748b', 500, 'middle')
            x += w + 4
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xml:space="preserve" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#070b16"/><stop offset="1" stop-color="#0c1428"/></linearGradient>
  <radialGradient id="glow" cx="0.85" cy="0.1" r="0.7"><stop offset="0" stop-color="{accent}" stop-opacity="0.35"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>
  <marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#64748b"/></marker>
  <style>text {{ white-space: pre; }}</style>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<rect width="{W}" height="{H}" fill="url(#glow)"/>
{grid}
<rect x="24" y="18" width="752" height="324" rx="14" fill="#0b1220" stroke="#ffffff" stroke-opacity="0.09"/>
<rect x="24" y="18" width="752" height="38" rx="14" fill="#111a2e"/>
<rect x="24" y="44" width="752" height="12" fill="#111a2e"/>
<line x1="24" y1="56" x2="776" y2="56" stroke="#ffffff" stroke-opacity="0.07"/>
<circle cx="46" cy="37" r="5.5" fill="#ef4444" opacity="0.85"/><circle cx="64" cy="37" r="5.5" fill="#f59e0b" opacity="0.85"/><circle cx="82" cy="37" r="5.5" fill="#22c55e" opacity="0.85"/>
{tabs_svg}
{t(760, 41, title, 11.5, '#94a3b8', 500, 'end')}
{body}
</svg>'''


# ---------------------------------------------------------------- covers
def lakehouse():
    b = []
    b.append(t(48, 84, 'Medallion architecture · Azure Databricks + Delta Lake', 12, '#94a3b8', 500))
    srcs = [('ERP / SQL', 100), ('APIs', 150), ('Files / CSV', 200)]
    for name, y in srcs:
        b.append(node(48, y, 104, 34, name, SLATE, size=11.5))
        b.append(arrow(152, y + 17, 196, 167, '#475569', curve=1))
    layers = [('BRONZE', 'raw · append', BRONZE, 200), ('SILVER', 'clean · conformed', SILVER, 350), ('GOLD', 'business-ready', GOLD, 500)]
    for name, sub, c, x in layers:
        b.append(rect(x, 110, 124, 116, fill=c, rx=12, opacity=0.1))
        b.append(rect(x, 110, 124, 116, stroke=c, rx=12, sw=1.6))
        b.append(t(x + 62, 140, name, 15, c, 800, 'middle'))
        b.append(t(x + 62, 158, sub, 10.5, '#94a3b8', 500, 'middle'))
        for i in range(3):
            b.append(rect(x + 18, 170 + i * 15, 88, 9, fill=c, rx=3, opacity=0.35 - i * 0.08))
    b.append(arrow(326, 168, 346, 168))
    b.append(arrow(476, 168, 496, 168))
    b.append(arrow(626, 168, 652, 140))
    b.append(arrow(626, 168, 652, 205))
    b.append(node(654, 116, 100, 40, 'Power BI', AMBER, size=12))
    b.append(node(654, 184, 100, 40, 'ML models', PURPLE, size=12))
    # notebook strip
    b.append(rect(48, 248, 706, 78, fill='#0f172a', rx=10, stroke='#1e293b'))
    b.append(t(62, 270, '%python', 11, '#64748b', 400, mono=True))
    b.append(t(62, 290, 'df = spark.read.table("bronze.orders")', 12, '#e2e8f0', mono=True))
    b.append(t(62, 310, '(df.dropDuplicates(["order_id"]).write.format("delta").mode("merge").saveAsTable("silver.orders"))', 11, CYAN, mono=True))
    b.append(pill(660, 258, '✓ Succeeded', GREEN))
    return frame('databricks · lakehouse_pipeline', BLUE, ''.join(b), ['Workflow', 'Notebook', 'Delta'])


def distributed_etl():
    b = [t(48, 84, 'DAG: daily_sales_etl  ·  schedule 0 2 * * *', 12, '#94a3b8', 500)]
    tasks = [
        ('extract_api', 60, 110, GREEN), ('extract_db', 60, 190, GREEN),
        ('validate_raw', 230, 150, GREEN), ('spark_transform', 400, 110, GREEN),
        ('spark_aggregate', 400, 190, GREEN), ('load_warehouse', 570, 150, BLUE),
    ]
    for name, x, y, c in tasks:
        b.append(rect(x, y, 146, 40, fill='#0f172a', rx=8, stroke=c, sw=1.5))
        b.append(rect(x, y, 6, 40, fill=c, rx=3))
        b.append(t(x + 18, y + 25, name, 12, '#e2e8f0', 500, mono=True))
    b += [arrow(206, 130, 228, 165, curve=1), arrow(206, 210, 228, 175, curve=1),
          arrow(376, 165, 398, 130, curve=1), arrow(376, 175, 398, 210, curve=1),
          arrow(546, 130, 568, 165, curve=1), arrow(546, 210, 568, 175, curve=1)]
    # run history grid
    b.append(t(48, 268, 'Run history', 11.5, '#94a3b8', 600))
    for col in range(24):
        for row in range(3):
            c = GREEN if not (col == 9 and row == 1) else AMBER
            if col == 23 and row == 2:
                c = BLUE
            b.append(rect(48 + col * 18, 278 + row * 16, 13, 11, fill=c, rx=2.5, opacity=0.85))
    b.append(node(500, 270, 116, 50, 'Docker', CYAN, 'supervised', size=12))
    b.append(node(632, 270, 122, 50, 'Auto-retry', AMBER, 'recovery x3', size=12))
    return frame('airflow · graph view', CYAN, ''.join(b), ['Graph', 'Grid', 'Logs'])


def warehouse():
    b = [t(48, 84, 'dbt lineage  ·  MongoDB → PostgreSQL (dlt) → staging → intermediate → marts', 12, '#94a3b8', 500)]
    cols = [
        (48, 'SOURCES', SLATE, ['mongo.divisions', 'mongo.reports', 'excel.budget']),
        (230, 'STAGING', CYAN, ['stg_divisions', 'stg_reports', 'stg_budget']),
        (412, 'INTERMEDIATE', PURPLE, ['int_activity', 'int_spending']),
        (594, 'MARTS', GREEN, ['fct_activity', 'dim_department']),
    ]
    pos = {}
    for x, head, c, items in cols:
        b.append(t(x, 112, head, 10.5, c, 700))
        n = len(items)
        for i, it in enumerate(items):
            y = 124 + i * 52 + (3 - n) * 26
            b.append(rect(x, y, 158, 36, fill='#0f172a', rx=8, stroke=c, sw=1.4))
            b.append(t(x + 12, y + 23, it, 11.5, '#e2e8f0', 500, mono=True))
            pos[it] = (x, y)
    links = [('mongo.divisions', 'stg_divisions'), ('mongo.reports', 'stg_reports'), ('excel.budget', 'stg_budget'),
             ('stg_divisions', 'int_activity'), ('stg_reports', 'int_activity'), ('stg_budget', 'int_spending'),
             ('stg_divisions', 'int_spending'), ('int_activity', 'fct_activity'), ('int_spending', 'fct_activity'),
             ('stg_divisions', 'dim_department')]
    for a, c in links:
        (x1, y1), (x2, y2) = pos[a], pos[c]
        b.append(arrow(x1 + 158, y1 + 18, x2 - 2, y2 + 18, '#475569', curve=1))
    b.append(rect(48, 290, 706, 38, fill='#0f172a', rx=8, stroke='#1e293b'))
    b.append(t(62, 314, '$ dbt build --select +marts', 12, '#e2e8f0', mono=True))
    b.append(t(740, 314, 'PASS=24  WARN=0  ERROR=0', 12, GREEN, 600, 'end', mono=True))
    return frame('dbt docs · lineage', PURPLE, ''.join(b), ['Lineage', 'Models', 'Tests'])


def sports_analytics():
    b = []
    b.append(rect(48, 72, 330, 256, fill='#0f172a', rx=10, stroke='#1e293b'))
    b.append(t(62, 94, 'Worksheet · ANALYTICS.MARTS', 11, '#64748b', 500))
    sql = ['SELECT athlete_id,', '  AVG(session_load)  AS avg_load,', '  COUNT(*)           AS sessions,',
           '  SUM(app_opens)     AS engagement', 'FROM fct_training', 'WHERE week >= DATEADD(week, -8,', '      CURRENT_DATE)',
           'GROUP BY athlete_id;']
    for i, line in enumerate(sql):
        kw = line.split(' ')[0].strip() in ('SELECT', 'FROM', 'WHERE', 'GROUP')
        b.append(t(62, 120 + i * 22, line, 12, CYAN if kw else '#e2e8f0', 500 if kw else 400, mono=True))
    b.append(pill(62, 296, '❄ Snowflake', CYAN))
    b.append(pill(160, 296, 'dbt', ORANGE))
    # chart
    b.append(rect(394, 72, 360, 256, fill='#0f172a', rx=10, stroke='#1e293b'))
    b.append(t(410, 96, 'Training load vs engagement (8 weeks)', 12, '#e2e8f0', 600))
    vals = [42, 55, 48, 63, 70, 58, 76, 82]
    eng = [30, 38, 41, 47, 52, 55, 61, 66]
    for i, v in enumerate(vals):
        x = 418 + i * 40
        b.append(rect(x, 300 - v * 2.2, 22, v * 2.2, fill=PINK, rx=4, opacity=0.75))
    pts = [(429 + i * 40, 300 - e * 2.6) for i, e in enumerate(eng)]
    b.append(polyline(pts, AMBER, 2.6))
    for p in pts:
        b.append(f'<circle cx="{p[0]}" cy="{p[1]}" r="3.5" fill="{AMBER}"/>')
    b.append(f'<line x1="410" y1="300" x2="740" y2="300" stroke="#334155"/>')
    b.append(rect(418, 108, 10, 10, fill=PINK, rx=2) + t(434, 117, 'load', 10.5, '#94a3b8'))
    b.append(rect(476, 108, 10, 10, fill=AMBER, rx=2) + t(492, 117, 'engagement', 10.5, '#94a3b8'))
    return frame('snowflake · sports_analytics', PINK, ''.join(b), ['Worksheet', 'Features'])


def wesport():
    b = []
    # phone 1: profile with radar
    def phone(x):
        return rect(x, 66, 176, 266, fill='#0f172a', rx=20, stroke='#334155', sw=1.6) + rect(x + 62, 72, 52, 6, fill='#334155', rx=3)
    b.append(phone(96))
    b.append(f'<circle cx="138" cy="106" r="16" fill="{CYAN}" opacity="0.3"/>' + t(138, 111, 'YB', 11, '#fff', 700, 'middle'))
    b.append(t(162, 102, 'Yassine B.', 12, '#f8fafc', 600) + t(162, 118, 'Level 7 · Midfielder', 10, '#94a3b8'))
    cx, cy, r = 184, 200, 58
    axes = ['Speed', 'Stamina', 'Passing', 'Shooting', 'Defense', 'Vision']
    vals = [0.8, 0.7, 0.9, 0.55, 0.6, 0.85]
    for k in (1, 0.66, 0.33):
        pts = ' '.join(f'{cx + r * k * math.cos(math.pi * 2 * i / 6 - math.pi / 2):.1f},{cy + r * k * math.sin(math.pi * 2 * i / 6 - math.pi / 2):.1f}' for i in range(6))
        b.append(f'<polygon points="{pts}" fill="none" stroke="#334155"/>')
    pts = ' '.join(f'{cx + r * v * math.cos(math.pi * 2 * i / 6 - math.pi / 2):.1f},{cy + r * v * math.sin(math.pi * 2 * i / 6 - math.pi / 2):.1f}' for i, v in enumerate(vals))
    b.append(f'<polygon points="{pts}" fill="{CYAN}" fill-opacity="0.28" stroke="{CYAN}" stroke-width="2"/>')
    for i, a in enumerate(axes):
        ang = math.pi * 2 * i / 6 - math.pi / 2
        b.append(t(cx + (r + 14) * math.cos(ang), cy + (r + 14) * math.sin(ang) + 3, a, 8.5, '#94a3b8', 500, 'middle'))
    for i, (badge, c) in enumerate([('🏅', GOLD), ('⚡', AMBER), ('🎯', PINK)]):
        b.append(f'<circle cx="{132 + i * 52}" cy="300" r="15" fill="{c}" opacity="0.2"/>' + t(132 + i * 52, 305, badge, 13, '#fff', 400, 'middle'))
    # phone 2: chat
    b.append(phone(312))
    b.append(t(400, 104, 'Coach Amine · online', 11, '#f8fafc', 600, 'middle'))
    msgs = [(False, 'Great session today!'), (True, 'Thanks coach 💪'), (False, 'Focus on passing drills'), (True, 'On it for Friday')]
    for i, (me, m) in enumerate(msgs):
        w = len(m) * 6.1 + 18
        x = 470 - w if me else 324
        b.append(rect(x, 122 + i * 42, w, 28, fill=BLUE if me else '#1e293b', rx=12, opacity=0.9))
        b.append(t(x + 9, 140 + i * 42, m, 10.5, '#fff'))
    b.append(rect(324, 296, 150, 26, fill='#1e293b', rx=13) + t(336, 313, 'Message…', 10, '#64748b'))
    # backend side
    b.append(node(530, 92, 220, 44, 'PostgreSQL · JSONB', GREEN, 'scores {speed, stamina, …}', size=12))
    b.append(node(530, 156, 220, 44, 'Socket.io', SLATE, 'real-time chat', size=12))
    b.append(node(530, 220, 104, 44, 'BullMQ', RED, 'jobs', size=12))
    b.append(node(646, 220, 104, 44, 'FCM', AMBER, 'push', size=12))
    b.append(rect(530, 280, 220, 44, fill='#0f172a', rx=9, stroke='#1e293b'))
    b.append(t(542, 300, 'As a player, I want to see my', 10, '#94a3b8'))
    b.append(t(542, 315, 'progress per skill axis…', 10, '#94a3b8'))
    return frame('wesport · coaching platform', CYAN, ''.join(b))


def observability():
    b = []
    stats = [('Uptime', '99.98%', GREEN), ('p95 latency', '182 ms', CYAN), ('Errors / min', '0.4', AMBER), ('Active alerts', '1', RED)]
    for i, (k, v, c) in enumerate(stats):
        x = 48 + i * 178
        b.append(rect(x, 70, 166, 62, fill='#0f172a', rx=8, stroke='#1e293b'))
        b.append(t(x + 12, 90, k, 10.5, '#94a3b8', 500))
        b.append(t(x + 12, 120, v, 22, c, 700))
    # timeseries
    b.append(rect(48, 144, 430, 184, fill='#0f172a', rx=8, stroke='#1e293b'))
    b.append(t(62, 166, 'CPU usage by node', 11.5, '#e2e8f0', 600))
    import random
    random.seed(4)
    for c, base in ((GREEN, 250), (CYAN, 270), (PURPLE, 290)):
        pts, y = [], base
        for i in range(40):
            y = max(185, min(312, y + random.uniform(-9, 9)))
            pts.append((62 + i * 10.3, y))
        b.append(polyline(pts, c, 1.8))
    # anomaly spike
    spike = [(300, 290), (312, 230), (322, 196), (334, 236), (346, 286)]
    b.append(polyline(spike, RED, 2.4))
    b.append(rect(296, 182, 54, 132, fill=RED, rx=4, opacity=0.08))
    b.append(t(323, 178, 'anomaly', 10, RED, 600, 'middle'))
    # alert list + gauge
    b.append(rect(490, 144, 264, 184, fill='#0f172a', rx=8, stroke='#1e293b'))
    b.append(t(504, 166, 'Alert rules', 11.5, '#e2e8f0', 600))
    alerts = [('HighCPUUsage', 'FIRING', RED), ('DiskWillFillIn4h', 'OK', GREEN), ('PodRestartLoop', 'OK', GREEN), ('HighLatencyP95', 'PENDING', AMBER)]
    for i, (a, s, c) in enumerate(alerts):
        y = 186 + i * 34
        b.append(f'<circle cx="510" cy="{y + 9}" r="4.5" fill="{c}"/>')
        b.append(t(522, y + 13, a, 11.5, '#e2e8f0', mono=True))
        b.append(t(740, y + 13, s, 10.5, c, 700, 'end'))
    return frame('grafana · platform-overview', AMBER, ''.join(b), ['Overview', 'Nodes', 'Alerts'])


def nl_to_sql():
    b = []
    b.append(rect(48, 72, 706, 44, fill='#1e293b', rx=12))
    b.append(t(66, 99, '💬  Which 5 regions had the highest sales last quarter?', 13, '#f8fafc', 500))
    b.append(pill(640, 84, 'Ollama · local', GREEN))
    b.append(rect(48, 128, 400, 200, fill='#0f172a', rx=10, stroke='#1e293b'))
    b.append(t(62, 150, 'Generated SQL', 11, '#64748b', 600))
    sql = [('SELECT', ' r.region_name,'), ('', '       SUM(o.amount) AS total_sales'), ('FROM', ' orders o'),
           ('JOIN', ' regions r ON r.id = o.region_id'), ('WHERE', " o.order_date >= date_trunc('quarter',"),
           ('', "       now()) - interval '3 months'"), ('GROUP BY', ' r.region_name'), ('ORDER BY', ' total_sales DESC'), ('LIMIT', ' 5;')]
    for i, (kw, rest) in enumerate(sql):
        y = 174 + i * 17
        # one <text> per line so the keyword and the rest never overlap, whatever the font
        b.append(f'<text x="62" y="{y}" font-family="{MONO}" font-size="11.5" fill="#e2e8f0">'
                 f'<tspan fill="{PURPLE}" font-weight="600">{escape(kw)}</tspan>{escape(rest)}</text>')
    b.append(rect(460, 128, 294, 200, fill='#0f172a', rx=10, stroke='#1e293b'))
    b.append(t(474, 150, 'Result · 5 rows · 38 ms', 11, '#64748b', 600))
    rows = [('Casablanca-Settat', 1.84), ('Rabat-Salé-Kénitra', 1.21), ('Tanger-Tétouan', 0.97), ('Marrakech-Safi', 0.88), ('Fès-Meknès', 0.71)]
    b.append(t(474, 176, 'region_name', 11, PURPLE, 600, mono=True) + t(740, 176, 'total (M MAD)', 11, PURPLE, 600, 'end', mono=True))
    for i, (r, v) in enumerate(rows):
        y = 202 + i * 25
        b.append(rect(474, y - 10, v / 1.84 * 266, 16, fill=BLUE, rx=3, opacity=0.18))
        b.append(t(480, y + 2, r, 11.5, '#e2e8f0'))
        b.append(t(740, y + 2, f'{v:.2f}', 11.5, '#e2e8f0', 600, 'end', mono=True))
    return frame('nl-to-sql assistant', PURPLE, ''.join(b))


def rag_baseline():
    b = []
    for i in range(3):
        x, y = 56 + i * 14, 84 + i * 12
        b.append(rect(x, y, 96, 124, fill='#e2e8f0', rx=6, opacity=0.9 - i * 0.25))
    for i in range(7):
        b.append(rect(92, 130 + i * 12, 64 - (i % 3) * 12, 5, fill='#94a3b8', rx=2))
    b.append(t(124, 236, 'technical PDFs', 10.5, '#94a3b8', 500, 'middle'))
    b.append(arrow(172, 160, 204, 160))
    for i in range(5):
        b.append(rect(208, 104 + i * 24, 92, 18, fill=CYAN, rx=4, opacity=0.18 + i * 0.05))
        b.append(t(254, 117 + i * 24, f'chunk_{i + 1:02d}', 10, CYAN, 600, 'middle', mono=True))
    b.append(t(254, 236, 'chunks', 10.5, '#94a3b8', 500, 'middle'))
    b.append(arrow(304, 160, 336, 160))
    import random
    random.seed(7)
    b.append(rect(340, 96, 120, 128, fill='#0f172a', rx=10, stroke=PURPLE))
    for _ in range(38):
        x, y = random.uniform(352, 448), random.uniform(108, 212)
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{PURPLE}" opacity="0.7"/>')
    b.append(f'<circle cx="412" cy="150" r="20" fill="none" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="4 3"/>')
    b.append(t(400, 236, 'FAISS · top-k', 10.5, '#94a3b8', 500, 'middle'))
    b.append(arrow(464, 160, 496, 160))
    b.append(rect(500, 84, 254, 160, fill='#0f172a', rx=10, stroke='#1e293b'))
    b.append(t(514, 106, 'Q: What is the max torque of motor M3?', 11.5, '#f8fafc', 600))
    ans = ['The M3 motor is rated for a maximum', 'torque of 12 N·m at 3,000 rpm, with', 'a 20% overload allowed for 10 s.']
    for i, a in enumerate(ans):
        b.append(t(514, 132 + i * 18, a, 11.5, '#cbd5e1'))
    b.append(pill(514, 196, 'manual.pdf · p.14', AMBER))
    b.append(pill(640, 196, 'specs.pdf · p.3', AMBER))
    b.append(rect(48, 262, 706, 64, fill='#0f172a', rx=10, stroke='#1e293b'))
    b.append(t(62, 286, 'POST /ask', 12, GREEN, 700, mono=True))
    b.append(t(140, 286, '{"question": "What is the max torque of motor M3?"}', 12, '#e2e8f0', mono=True))
    b.append(t(62, 310, 'LangChain · HuggingFace embeddings · FastAPI', 11, '#64748b', mono=True))
    return frame('rag-baseline · document q&a', CYAN, ''.join(b))


def rag_agent():
    b = [t(48, 84, 'Agent trace', 12, '#94a3b8', 600)]
    steps = [
        ('PLAN', 'Need the pump rating AND the pipe limit to compare', PURPLE),
        ('TOOL', 'search_docs("pump P-200 max pressure")  → 4 passages', CYAN),
        ('CHECK', 'Pump rating found · pipe limit missing → search again', AMBER),
        ('TOOL', 'search_docs("DN50 pipe pressure limit")  → 3 passages', CYAN),
        ('ANSWER', 'P-200 (16 bar) exceeds the DN50 limit (10 bar): add a relief valve', GREEN),
    ]
    for i, (k, s, c) in enumerate(steps):
        y = 96 + i * 44
        b.append(f'<circle cx="62" cy="{y + 16}" r="7" fill="{c}"/>')
        if i < len(steps) - 1:
            b.append(f'<line x1="62" y1="{y + 24}" x2="62" y2="{y + 52}" stroke="#334155" stroke-width="2"/>')
        b.append(rect(80, y, 470, 32, fill='#0f172a', rx=8, stroke='#1e293b'))
        b.append(t(92, y + 21, k, 10.5, c, 700, mono=True))
        b.append(t(150, y + 21, s, 11.5, '#e2e8f0'))
    b.append(rect(566, 96, 188, 120, fill='#0f172a', rx=10, stroke='#1e293b'))
    b.append(t(580, 118, 'Tools', 11, '#64748b', 600))
    b.append(pill(580, 128, 'search_docs', CYAN))
    b.append(pill(580, 156, 'rerank', PURPLE))
    b.append(pill(580, 184, 'cite_sources', AMBER))
    b.append(node(566, 228, 188, 46, '🐳 Docker', BLUE, 'FastAPI microservice', size=12))
    b.append(pill(566, 290, 'steps: 4', SLATE))
    b.append(pill(650, 290, 'grounded ✓', GREEN))
    return frame('langchain agent · multi-step rag', PURPLE, ''.join(b))


def fine_tuning():
    b = []
    b.append(rect(48, 72, 360, 256, fill='#0f172a', rx=10, stroke='#1e293b'))
    b.append(t(62, 96, 'Training loss · LoRA r=16', 12, '#e2e8f0', 600))
    for i in range(5):
        y = 120 + i * 40
        b.append(f'<line x1="62" y1="{y}" x2="394" y2="{y}" stroke="#1e293b"/>')
    # loss starts high (top of the chart) and decays towards the bottom
    loss = [(62 + i * 8.3, 288 - 160 * math.exp(-i / 8)) for i in range(41)]
    evl = [(62 + i * 8.3, 280 - 145 * math.exp(-i / 9)) for i in range(41)]
    b.append(area(loss, 300, PINK))
    b.append(polyline(evl, AMBER, 1.8))
    b.append(rect(300, 106, 10, 10, fill=PINK, rx=2) + t(316, 115, 'train', 10.5, '#94a3b8'))
    b.append(rect(350, 106, 10, 10, fill=AMBER, rx=2) + t(366, 115, 'eval', 10.5, '#94a3b8'))
    b.append(rect(420, 72, 334, 112, fill='#0f172a', rx=10, stroke='#1e293b'))
    cfg = [('base_model', '"mistral-7b"'), ('quantization', '"4bit-nf4"  # QLoRA'), ('lora_r', '16'), ('target_modules', '["q_proj","v_proj"]')]
    for i, (k, v) in enumerate(cfg):
        b.append(t(434, 98 + i * 22, k, 11.5, CYAN, mono=True))
        b.append(t(560, 98 + i * 22, v, 11.5, '#e2e8f0', mono=True))
    b.append(rect(420, 196, 334, 132, fill='#0f172a', rx=10, stroke='#1e293b'))
    b.append(t(434, 218, 'Structured output', 11, '#64748b', 600))
    js = ['{', '  "doc_type": "invoice",', '  "supplier": "ACME SARL",', '  "total": 18450.00,', '  "currency": "MAD"', '}']
    for i, line in enumerate(js):
        b.append(t(434, 238 + i * 15, line, 11.5, GREEN if ':' in line else '#e2e8f0', mono=True))
    return frame('huggingface · lora fine-tuning', PINK, ''.join(b), ['Train', 'Eval', 'Extract'])


def langgraph():
    b = [t(48, 84, 'StateGraph · report_workflow', 12, '#94a3b8', 600)]
    n = {
        'START': (60, 170, 70, 36, SLATE), 'router': (160, 170, 110, 36, PURPLE),
        'retriever': (310, 110, 120, 36, CYAN), 'analyst': (310, 230, 120, 36, BLUE),
        'writer': (470, 170, 110, 36, GREEN), 'reviewer': (620, 110, 120, 36, AMBER), 'END': (640, 230, 80, 36, SLATE),
    }
    for k, (x, y, w, h, c) in n.items():
        b.append(node(x, y, w, h, k, c, size=12, mono=True))
    b += [arrow(130, 188, 158, 188), arrow(270, 188, 308, 128, curve=1), arrow(270, 188, 308, 248, curve=1),
          arrow(430, 128, 468, 188, curve=1), arrow(430, 248, 468, 188, curve=1), arrow(580, 188, 618, 128, curve=1),
          arrow(580, 188, 638, 248, curve=1)]
    b.append('<path d="M680,108 C680,70 525,70 525,166" fill="none" stroke="#f59e0b" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#ah)"/>')
    b.append(t(604, 80, 'revise', 10.5, AMBER, 600, 'middle'))
    b.append(rect(48, 286, 706, 42, fill='#0f172a', rx=8, stroke='#1e293b'))
    b.append(t(62, 312, 'state = { question, docs[], analysis, draft, review }', 12, '#e2e8f0', mono=True))
    b.append(pill(610, 297, 'GCP · Cloud Run', BLUE))
    return frame('langgraph · orchestration', GREEN, ''.join(b))


def genai_eval():
    b = []
    b.append(rect(48, 72, 380, 256, fill='#0f172a', rx=10, stroke='#1e293b'))
    b.append(t(62, 96, 'LLM draft · Section 3 — Objectives', 12, '#e2e8f0', 600))
    # (segment, colour) pairs: verified facts in green, the unsupported number in red
    text = [[('The study enrolls ', None), ('120 participants', GREEN), (' aged', None)],
            [('18 to 65', GREEN), (' across ', None), ('4 sites', GREEN), ('. The primary', None)],
            [('endpoint is the change in score at', None)],
            [('week 12', GREEN), (', measured against baseline.', None)],
            [('Follow-up lasts ', None), ('24 weeks', GREEN), (', with a', None)],
            [('safety review after ', None), ('30 patients', RED), ('.', None)]]
    for i, segs in enumerate(text):
        spans = ''.join(f'<tspan fill="{c}" font-weight="700">{escape(s)}</tspan>' if c else escape(s) for s, c in segs)
        b.append(f'<text x="62" y="{124 + i * 22}" font-family="{SANS}" font-size="12" fill="#cbd5e1">{spans}</text>')
    b.append(t(62, 290, '▲ "30 patients" not found in source', 11, RED, 600))
    b.append(t(62, 310, '● planted error · caught', 11, AMBER, 600))
    b.append(rect(440, 72, 314, 256, fill='#0f172a', rx=10, stroke='#1e293b'))
    b.append(t(454, 96, 'Evaluation scorecard', 12, '#e2e8f0', 600))
    checks = [('Required facts present', '6 / 6', GREEN), ('Numbers grounded in source', '5 / 6', AMBER), ('LLM-as-judge faithfulness', '4.6 / 5', GREEN),
              ('Consistency across 5 drafts', '0.92', GREEN), ('Planted errors caught', '10 / 10', GREEN)]
    for i, (k, v, c) in enumerate(checks):
        y = 116 + i * 40
        b.append(rect(454, y, 286, 30, fill=c, rx=6, opacity=0.08))
        b.append(t(466, y + 20, k, 11.5, '#e2e8f0'))
        b.append(t(728, y + 20, v, 11.5, c, 700, 'end', mono=True))
    return frame('genai lab · draft & evaluate', ORANGE, ''.join(b))


COVERS = {
    'lakehouse': lakehouse, 'distributed-etl': distributed_etl, 'data-warehouse': warehouse,
    'sports-analytics': sports_analytics, 'wesport': wesport, 'observability': observability,
    'nl-to-sql': nl_to_sql, 'rag-baseline': rag_baseline, 'rag-agent': rag_agent,
    'llm-fine-tuning': fine_tuning, 'langgraph': langgraph, 'genai-eval': genai_eval,
}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for name, fn in COVERS.items():
        with open(os.path.join(OUT, f'{name}.svg'), 'w', encoding='utf-8') as f:
            f.write(fn())
        print('wrote', name)
