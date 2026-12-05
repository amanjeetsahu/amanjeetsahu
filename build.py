#!/usr/bin/env python3
"""Generate light/dark SVG assets for the GitHub profile README.

Edit CONTENT below, then run:  python3 build.py
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).parent / "assets"
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"

THEMES = {
    "light": dict(bg0="#f6f8fa", bg1="#ffffff", card="#ffffff", border="#d1d9e0", text="#1f2328",
                  muted="#59636e", faint="#e3e8ee", accent="#0b7f86", accent2="#1f6feb",
                  chip="#eef6f7", chipb="#c7e3e5"),
    "dark": dict(bg0="#0d1117", bg1="#161b22", card="#161b22", border="#30363d", text="#e6edf3",
                 muted="#9198a1", faint="#21262d", accent="#3cc6c4", accent2="#58a6ff",
                 chip="#132a2e", chipb="#1f4d52"),
}

# ---------------------------------------------------------------- content
NAME = "Amanjeet Sahu"
ROLE = "CTO · Engineering Leader · AI Platforms"
TAGLINE = ("I build production AI that cuts water loss for cities: a multi-tenant platform, "
           "agentic assistants and the ML, data and cloud infrastructure underneath, "
           "now live in 12 cities across 4 countries.")
PLACE = "Bengaluru, India · SmartTerra"

LINKS = [  # (label, icon, url)
    ("LinkedIn", "linkedin", "https://www.linkedin.com/in/amanjeetsahu"),
    ("SmartTerra", "globe", "https://smartterra.io"),
]

HIGHLIGHTS = [  # (big, small)
    ("12 cities", "across India, Singapore, the Philippines, Indonesia"),
    ("10.8M L/day", "verified water savings in 9 months"),
    ("10 engineers", "led across ML, data, platform, web and mobile"),
    ("ISO 27001", "certification led as security officer"),
]

CARDS = [  # (slug, title, tag, body)
    ("aquabot", "AquaBot", "Agentic AI",
     "Multi-agent assistant for water utilities. Moved from LangChain to LangGraph, "
     "RAG over live network data and documents, traced with Langfuse. Piloting with utilities."),
    ("platform", "Water-loss platform", "0 → 1",
     "Multi-tenant platform that pinpoints leaks (up to 75% accuracy) and faulty meters (80%). "
     "Web and mobile apps, APIs, alerts and work orders for field teams."),
    ("mlops", "AI platform on AKS", "MLOps",
     "Self-hosted ML experimentation and serving with Kubeflow and KServe behind Dex SSO, "
     "plus confidential-computing deployments on Azure."),
    ("data", "Data platform", "Batch + streaming",
     "Airflow, Dagster, Airbyte and Debezium CDC into PostgreSQL HA and MongoDB, Superset for BI. "
     "Autoscaling cut cloud spend by about 25–30%."),
]

EXPERIENCE = [  # (years, role, org, line)
    ("2024 – now", "Chief Technology Officer", "SmartTerra",
     "Team of up to 10, roadmap, hiring, ISO 27001, AquaBot, AKS platforms"),
    ("2021 – 2024", "Senior Software Engineer, AI/ML", "SmartTerra",
     "Built the platform 0→1; full-stack lead; utilities in 5 Indian states"),
    ("2020 – 2021", "Machine Learning Engineer", "SmartTerra",
     "Demand forecasting, illegal-connection detection, anomaly detection"),
    ("2019 – 2020", "Data Scientist (Intern)", "SupervisedLearning.com",
     "Client analytics; designed the NLP 100 Hours course"),
]

TOOLBOX = [  # (group, items)
    ("AI / ML", ["LLMs", "LangGraph", "LangChain", "Langfuse", "RAG", "PyTorch", "XGBoost"]),
    ("MLOps & Cloud", ["Azure", "Kubernetes (AKS)", "Kubeflow", "KServe", "Helm", "OpenTofu", "GitLab CI"]),
    ("Data", ["Airflow", "Dagster", "Airbyte", "Debezium", "PostgreSQL", "MongoDB", "Superset"]),
    ("Apps & Ops", ["Python", "TypeScript", "React", "React Native", "Flask", "Grafana · Loki · Tempo"]),
]

# ---------------------------------------------------------------- helpers
ICONS = {
    "linkedin": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6zM2 9h4v12H2z"/><circle cx="4" cy="4" r="2"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20a14.5 14.5 0 0 0 0-20M2 12h20"/>',
}


def wrap(text, width_px, size):
    """Greedy wrap using an average glyph width estimate."""
    max_chars = max(8, int(width_px / (size * 0.55)))
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if len(trial) > max_chars and cur:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines


def t(x, y, s, size, fill, weight=400, anchor="start", family=FONT, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{extra}>{escape(s)}</text>')


def svg(w, h, label, body):
    lab = escape(label)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{lab}"><title>{lab}</title>{body}</svg>\n')


def frame(w, h, c, grad=True):
    fill = "url(#bgg)" if grad else c["card"]
    defs = (f'<defs><linearGradient id="bgg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["bg0"]}"/>'
            f'<stop offset="1" stop-color="{c["bg1"]}"/></linearGradient>'
            f'<clipPath id="clip"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12"/></clipPath></defs>')
    return defs + f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="12" fill="{fill}" stroke="{c["border"]}"/>'


def network(c, x0, y0, w, h):
    """Decorative pipe-network motif: grid of pipes, a few sensor nodes, one highlighted leak."""
    out = []
    step = 44
    cols, rows = w // step, h // step
    for i in range(cols + 1):
        out.append(f'<line x1="{x0+i*step}" y1="{y0}" x2="{x0+i*step}" y2="{y0+rows*step}" stroke="{c["faint"]}" stroke-width="2"/>')
    for j in range(rows + 1):
        out.append(f'<line x1="{x0}" y1="{y0+j*step}" x2="{x0+cols*step}" y2="{y0+j*step}" stroke="{c["faint"]}" stroke-width="2"/>')
    # flow path
    pts = [(0, 1), (2, 1), (2, 3), (4, 3), (4, 2), (6, 2)]
    pts = [(x0 + a * step, y0 + b * step) for a, b in pts if a <= cols and b <= rows]
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    out.append(f'<path d="{d}" fill="none" stroke="{c["accent"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" opacity="0.85"/>')
    for x, y in pts:
        out.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{c["bg1"]}" stroke="{c["accent"]}" stroke-width="2.5"/>')
    lx, ly = pts[3] if len(pts) > 3 else pts[-1]
    out.append(f'<circle cx="{lx}" cy="{ly}" r="16" fill="{c["accent2"]}" opacity="0.15"/>'
               f'<circle cx="{lx}" cy="{ly}" r="7" fill="{c["accent2"]}"/>')
    return "".join(out)


# ---------------------------------------------------------------- assets
def banner(c):
    w, h = 880, 300
    body = [frame(w, h, c), f'<g clip-path="url(#clip)">{network(c, 590, 18, 300, 290)}</g>']
    body.append(t(44, 64, PLACE.upper(), 12, c["accent"], 700, extra=' letter-spacing="1.5"'))
    body.append(t(44, 118, NAME, 46, c["text"], 700))
    body.append(t(44, 152, ROLE, 18, c["muted"], 600))
    body.append(f'<rect x="44" y="172" width="56" height="4" rx="2" fill="{c["accent"]}"/>')
    for i, line in enumerate(wrap(TAGLINE, 500, 16)):
        body.append(t(44, 210 + i * 25, line, 16, c["text"]))
    return svg(w, h, f"{NAME}, {ROLE}. {TAGLINE}", "".join(body))


def link_button(c, label, icon):
    w = int(48 + len(label) * 7.6)
    h = 34
    body = (f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="8" fill="{c["bg0"]}" stroke="{c["border"]}"/>'
            f'<svg x="13" y="9" width="16" height="16" viewBox="0 0 24 24" color="{c["accent"]}">'
            f'<g fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2">{ICONS[icon]}</g></svg>'
            + t(37, 21.6, label, 13, c["text"], 600))
    return svg(w, h, label, body)


def highlights(c):
    w, h = 880, 140
    n = len(HIGHLIGHTS)
    cw = (w - 2) / n
    body = [frame(w, h, c, grad=False)]
    for i, (big, small) in enumerate(HIGHLIGHTS):
        x = 1 + i * cw
        if i:
            body.append(f'<line x1="{x}" y1="22" x2="{x}" y2="{h-22}" stroke="{c["border"]}"/>')
        body.append(t(x + 24, 52, big, 24, c["accent"], 700))
        for k, line in enumerate(wrap(small, cw - 44, 13)):
            body.append(t(x + 24, 78 + k * 18, line, 13, c["muted"]))
    label = "Highlights: " + " ".join(f"{b}: {s}." for b, s in HIGHLIGHTS)
    return svg(w, h, label, "".join(body))


def card(c, title, tag, text):
    w, h = 434, 170
    body = [frame(w, h, c, grad=False),
            f'<rect x="0.5" y="0.5" width="5" height="{h-1}" rx="2" fill="{c["accent"]}"/>',
            t(26, 42, title, 18, c["text"], 700)]
    tw = int(len(tag) * 6.8 + 20)
    body.append(f'<rect x="{w-24-tw}" y="25" width="{tw}" height="22" rx="11" fill="{c["chip"]}" stroke="{c["chipb"]}"/>')
    body.append(t(w - 24 - tw / 2, 40, tag, 11.5, c["accent"], 600, "middle"))
    for i, line in enumerate(wrap(text, w - 52, 13.5)):
        body.append(t(26, 76 + i * 21, line, 13.5, c["muted"]))
    return svg(w, h, f"{title} ({tag}): {text}", "".join(body))


def experience(c):
    w = 880
    row = 66
    h = 40 + row * len(EXPERIENCE)
    body = [frame(w, h, c, grad=False)]
    x_line = 168
    body.append(f'<line x1="{x_line}" y1="40" x2="{x_line}" y2="{h-40}" stroke="{c["border"]}" stroke-width="2"/>')
    for i, (yrs, role, org, line) in enumerate(EXPERIENCE):
        y = 46 + i * row
        body.append(t(x_line - 22, y + 5, yrs, 13, c["muted"], 600, "end", MONO))
        first = i == 0
        body.append(f'<circle cx="{x_line}" cy="{y}" r="{7 if first else 5}" fill="{c["accent"] if first else c["card"]}" '
                    f'stroke="{c["accent"]}" stroke-width="2.5"/>')
        body.append(t(x_line + 24, y + 5, role, 16, c["text"], 700)
                    .replace("</text>", f'<tspan fill="{c["muted"]}" font-weight="400"> · {escape(org)}</tspan></text>'))
        body.append(t(x_line + 24, y + 28, line, 13.5, c["muted"]))
    label = "Experience: " + " ".join(f"{y}, {r} at {o}: {l}." for y, r, o, l in EXPERIENCE)
    return svg(w, h, label, "".join(body))


def toolbox(c):
    w = 880
    row = 50
    h = 32 + row * len(TOOLBOX)
    body = [frame(w, h, c, grad=False)]
    for i, (group, items) in enumerate(TOOLBOX):
        y = 30 + i * row
        body.append(t(28, y + 20, group.upper(), 11.5, c["accent"], 700, extra=' letter-spacing="1"'))
        x = 170
        for it in items:
            cw = int(len(it) * 7.3 + 24)
            body.append(f'<rect x="{x}" y="{y}" width="{cw}" height="30" rx="15" fill="{c["chip"]}" stroke="{c["chipb"]}"/>')
            body.append(t(x + cw / 2, y + 20, it, 13, c["text"], 500, "middle"))
            x += cw + 8
        assert x <= w - 12, f"toolbox row {group!r} overflows ({x}px)"
    label = "Toolbox: " + " ".join(f"{g}: {', '.join(i)}." for g, i in TOOLBOX)
    return svg(w, h, label, "".join(body))


def main():
    OUT.mkdir(exist_ok=True)
    for mode, c in THEMES.items():
        files = {
            "banner": banner(c),
            "highlights": highlights(c),
            "experience": experience(c),
            "toolbox": toolbox(c),
        }
        for label, icon, _ in LINKS:
            files[f"link-{label.lower()}"] = link_button(c, label, icon)
        for slug, title, tag, body in CARDS:
            files[f"card-{slug}"] = card(c, title, tag, body)
        for name, data in files.items():
            (OUT / f"{name}-{mode}.svg").write_text(data)
    print(f"wrote {len(list(OUT.glob('*.svg')))} svgs to {OUT}")


if __name__ == "__main__":
    main()
