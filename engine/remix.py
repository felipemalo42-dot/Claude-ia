"""Rehace solo los efectos sincronizados y la mezcla final de un vídeo (la voz y la música no cambian).
Lee trabajo/pistas (voz, música, efectos con la ganancia de masterización) y vuelve a masterizar a −14 LUFS."""
import sys, os, json, importlib
sys.path.insert(0, "/home/user/Claude-ia/engine")
import numpy as np, soundfile as sf, audio
vid = sys.argv[1]; M = importlib.import_module(f"videos.{vid}"); V = M.VIDEO
root = os.path.join("/home/user/Claude-ia", V["folder"]); wd = os.path.join(root, V["res_dir"]); sd = os.path.join(root, V["stems"])
tl = json.load(open(os.path.join(wd, "timeline.json"))); total = tl["total"]; beats = tl["beats"]
g0 = json.load(open(os.path.join(sd, "stems.json")))["ganancia_master"]
nar, tsr = sf.read(os.path.join(root, V["names"]["narr_wav"]), dtype="float32")   # narración sin procesar: la pista «voz» está recortada a ±1
mus = sf.read(os.path.join(sd, "musica.wav"), dtype="float64")[0] / g0; n = len(mus)
vox = audio.voice_chain(nar, tsr); vox = np.pad(vox, ((0, max(0, n - len(vox))), (0, 0)))[:n] * V.get("voice_gain", 1.0)
assert all(b.get("sfx") is None for b in V["beats"]), "este script solo rehace efectos de sfx_fn"
fx = np.zeros((n, 2))
for t_, name, g in V["sfx_fn"](total, beats):
    audio.place(fx, audio.to_stereo(audio.sfx(name)) * g, max(0.0, t_))
fx = fx * V.get("sfx_gain", 0.8)
mix = vox + mus + fx
mix = mix * np.minimum(1, np.minimum(np.arange(n) / (0.02 * audio.SR), 1))[:, None]
pre = mix.copy(); mix, lufs = audio.master(mix, -14.0)
g = float(np.sqrt(np.mean(mix ** 2)) / (np.sqrt(np.mean(pre ** 2)) + 1e-12))
for nm, x_ in (("voz", vox), ("musica", mus), ("efectos", fx)):
    sf.write(os.path.join(sd, f"{nm}.wav"), np.clip(x_ * g, -1, 1).astype(np.float32), audio.SR, subtype="PCM_24")
json.dump(dict(ganancia_master=g, lufs_entrada=float(lufs), nota="mezcla = (voz + musica + efectos) con limitador final a -14 LUFS"),
          open(os.path.join(sd, "stems.json"), "w"), ensure_ascii=False, indent=1)
gr = audio.master.last_gr; print(f"  mezcla rehecha: limitador máx. {gr['max_db']:.1f} dB · {gr['pct_over_1db']:.2f} % del tiempo por encima de 1 dB")
sf.write(os.path.join(wd, "mezcla_final.wav"), mix.astype(np.float32), audio.SR, subtype="PCM_16")
tl["lufs_in"] = round(lufs, 2); json.dump(tl, open(os.path.join(wd, "timeline.json"), "w"), ensure_ascii=False, indent=1)
print("ok", vid, round(total, 3))
