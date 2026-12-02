"""Storyboard de montaje y control de retención de un vídeo, a partir de su guion (videos/<id>.py) y su línea de tiempo.

Cada beat puede llevar sb=dict(accion=…, plano=…, camara=…, sonido=…, transicion=…, objetivo=…). La tabla añade la marca de
tiempo real, el texto exacto de la narración y el gameplay que se ve (fuente y segundo). El control de retención (V["retencion"])
responde a las cinco pruebas: 15 segundos, minuto 1, mitad, final y experiencia completa.

Uso: python storyboard.py <id>   → <carpeta>/trabajo/STORYBOARD.md
"""
import os, sys, json, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def mmss(t): return f"{int(t // 60):02d}:{t % 60:04.1f}"

def main(vid):
    M = importlib.import_module(f"videos.{vid}"); V = M.VIDEO
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", V["folder"]))
    tl = json.load(open(os.path.join(root, V["res_dir"], "timeline.json")))
    R = sys.modules[V["overlay"].__module__]
    class C: pass
    c = C(); c.V = V; c.tl = tl; c.W, c.H = V.get("size") or (1920, 1080); c.total = tl["total"]
    shots = R.table(c)["shots"]
    names = V.get("src_names", {})
    L = [f"# Storyboard — {V['title']}", "", f"Duración: {mmss(tl['total'])} · {len(tl['beats'])} secuencias · {len(shots)} planos", ""]
    for bi, (b, bd) in enumerate(zip(V["beats"], tl["beats"])):
        sb = b.get("sb") or {}
        text = " ".join(s["text"] for s in bd["sents"]) or "(sin narración)"
        mine = [s for s in shots if s.get("beat") == bi]
        vis = []
        for s in mine:
            src = s["src"]
            if src.startswith(("x:", "v:", "c:")):
                p = src[2:].split("@"); vis.append(f"{names.get(p[0], p[0])} {float(p[1]):.1f} s ({s['t1'] - s['t0']:.1f} s)")
            else: vis.append(f"gráfico {src[2:]} ({s['t1'] - s['t0']:.1f} s)")
        ch = f" · **{b['chapter'][1]}**" if b.get("chapter") else ""
        L += [f"### {mmss(bd['start'])}–{mmss(bd['end'])}{ch}", "",
              f"| | |", "|---|---|",
              f"| Narración | {text} |",
              f"| Gameplay / imagen | {'; '.join(vis) or '—'} |"]
        for k, lab in (("accion", "Acción visual"), ("plano", "Tipo de plano"), ("camara", "Movimiento de cámara"), ("sonido", "Diseño sonoro"),
                       ("transicion", "Transición"), ("objetivo", "Objetivo narrativo")):
            if sb.get(k): L.append(f"| {lab} | {sb[k]} |")
        if b.get("tono"): L.append(f"| Interpretación de la voz | {b['tono']} |")
        L.append("")
    ret = V.get("retencion")
    if ret:
        L += ["## Control de retención", ""] + [f"- **{k}:** {v}" for k, v in ret.items()] + [""]
    out = os.path.join(root, V["res_dir"], "STORYBOARD.md")
    open(out, "w", encoding="utf-8").write("\n".join(L)); print("escrito", out)

if __name__ == "__main__":
    main(sys.argv[1])
