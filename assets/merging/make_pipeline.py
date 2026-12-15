"""E2B post-training pipeline (v2.1 recipe; final model published as Borealis 2 E2B).

Facts (opd ledger, ledger/runs/joint-v21-1x-*.yaml, and each merge's graft_manifest.json):
  CPT merge   e2b-cos32-l045-5f-a1e3   onto E2B-it, lambda 0.45,
              masks reason 3e-3, long 3e-3, retention_en 1e-2, vision 3e-3, audio 1e-3 (2.0% zeroed)
  SFT merge   joint-v21-1x-sft-rm      onto the CPT merge, lambda 1, retention_en/long/vision 1e-3 (0.3%)
  CPO 1 merge joint-v21-1x-jcpo1-rm    same masks, onto the CPT merge
  CPO 2 merge joint-v21-1x-jcpo2-rm    same masks, onto the CPT merge
  RL          joint-v21-1x-jcpo2-v6f   from jcpo2-rm, post_rl_graft: false (status: pick)

Run: python3 assets/merging/make_pipeline.py  -> assets/merging/pipeline.svg
"""
from pathlib import Path

OUT = Path(__file__).parent

# Categorical slots in fixed order (validated: CVD + normal-vision pass on white).
MASK_COLOR = {
    "retention_en": "#257de0",
    "long": "#f47230",
    "vision": "#00b894",
    "reason": "#f2a600",
    "audio": "#ee7fac",
}
CPT_MASKS = [("retention_en", 1.0), ("reason", 0.3), ("long", 0.3), ("vision", 0.3), ("audio", 0.1)]
POST_MASKS = [("retention_en", 0.1), ("long", 0.1), ("vision", 0.1)]

INK = "#1f1f1f"
INK2 = "#5c5c5c"
LINE = "#8a8a8a"
BOX = "#f4f4f2"
BOX_EDGE = "#c9c9c4"
FONT = "-apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"


def svg(w, h, body, title):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}" font-family="{FONT}">
<title>{title}</title>
<defs>
  <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M0,0 L10,5 L0,10 z" fill="{LINE}"/>
  </marker>
</defs>
<rect width="{w}" height="{h}" fill="#ffffff"/>
{body}
</svg>
"""


def text(x, y, s, size=14, fill=INK, weight=400, anchor="start", style=""):
    st = f' font-style="{style}"' if style else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}"{st}>{s}</text>'


def chip(x, y, name, pct, size=12):
    """Colored swatch + label. Returns (svg, width)."""
    label = f"{name} {pct:g}%"
    w = 18 + len(label) * size * 0.56 + 8
    s = (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="22" rx="11" fill="#ffffff" stroke="{BOX_EDGE}"/>'
         f'<circle cx="{x + 11}" cy="{y + 11}" r="5" fill="{MASK_COLOR[name]}"/>'
         + text(x + 20, y + 15.5, label, size, INK2))
    return s, w


def chips(x, y, masks, max_w, size=12):
    out, cx, cy = [], x, y
    for name, pct in masks:
        _, w = chip(0, 0, name, pct, size)
        if cx + w > x + max_w and cx > x:
            cx, cy = x, cy + 28
        s, w = chip(cx, cy, name, pct, size)
        out.append(s)
        cx += w + 6
    return "".join(out), cy + 22


# ---------------------------------------------------------------- A: step list
def option_a():
    W = 600
    b = []
    b.append(text(20, 30, "E2B post-training pipeline", 17, weight=600))
    b.append(text(20, 50, "Each trained model is merged back with K-FAC masks before the next stage", 13, INK2))
    # start pill
    y = 72
    b.append(f'<rect x="20" y="{y}" width="200" height="34" rx="17" fill="#ffffff" stroke="{INK}" stroke-width="1.5"/>')
    b.append(text(120, y + 22, "Gemma 4 E2B-it", 14, weight=600, anchor="middle"))
    prev_bottom = (120, y + 34)
    rows = [
        ("CPT", "continued pretraining", "λ 0.45, onto E2B-it", CPT_MASKS),
        ("SFT", "joint SFT", "λ 1, onto the CPT merge", POST_MASKS),
        ("CPO, pass 1", "preference pairs", "λ 1, onto the CPT merge", POST_MASKS),
        ("CPO, pass 2", "preference pairs", "λ 1, onto the CPT merge", POST_MASKS),
        ("RL", "reinforcement learning", None, None),
    ]
    y += 64
    for name, sub, how, masks in rows:
        bx, bw, bh = 20, 200, 52
        # arrow into box
        b.append(f'<path d="M{prev_bottom[0]},{prev_bottom[1]} V{y - 2}" stroke="{LINE}" stroke-width="2" fill="none" marker-end="url(#arr)"/>'
                 if prev_bottom[0] == 120 else
                 f'<path d="M{prev_bottom[0]},{prev_bottom[1]} V{y - 18} H120 V{y - 2}" stroke="{LINE}" stroke-width="2" fill="none" marker-end="url(#arr)"/>')
        b.append(f'<rect x="{bx}" y="{y}" width="{bw}" height="{bh}" rx="8" fill="{BOX}" stroke="{BOX_EDGE}"/>')
        b.append(text(bx + 14, y + 22, name, 15, weight=600))
        b.append(text(bx + 14, y + 41, sub, 12.5, INK2))
        cy = y + bh / 2
        if masks:
            mx = 268
            b.append(f'<path d="M{bx + bw},{cy} H{mx - 16}" stroke="{LINE}" stroke-width="2" fill="none" marker-end="url(#arr)"/>')
            b.append(f'<circle cx="{mx}" cy="{cy}" r="14" fill="#ffffff" stroke="{INK}" stroke-width="1.5"/>')
            b.append(text(mx, cy + 5, "+", 16, weight=600, anchor="middle"))
            b.append(text(296, y + 12, "masked merge", 13, weight=600))
            b.append(text(296 + 112, y + 12, "· " + how, 12.5, INK2))
            c, bottom = chips(296, y + 20, masks, W - 316)
            b.append(c)
            prev_bottom = (mx, cy + 14)
            y = max(y + bh, bottom) + 44
        else:
            b.append(f'<path d="M{bx + bw},{cy} H{296 - 4}" stroke="{LINE}" stroke-width="2" fill="none" marker-end="url(#arr)"/>')
            b.append(f'<rect x="296" y="{cy - 17}" width="200" height="34" rx="17" fill="{INK}"/>')
            b.append(text(396, cy + 5, "Borealis 2 E2B", 14, "#ffffff", 600, "middle"))
            b.append(text(296, cy + 36, "no merge after RL", 12.5, INK2, style="italic"))
            y += bh + 40
    b.append(text(20, y, "% = share of the update's entries zeroed, ranked by each Fisher (ρ).", 12, INK2))
    return svg(W, y + 14, "".join(b), "E2B post-training pipeline, step list")

if __name__ == "__main__":
    (OUT / "pipeline.svg").write_text(option_a(), encoding="utf-8")
    print("wrote", OUT / "pipeline.svg")
