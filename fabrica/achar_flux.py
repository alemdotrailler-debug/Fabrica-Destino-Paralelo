"""Procura no Hugging Face uma cópia ABERTA do FLUX.1 schnell no formato diffusers (o original pede login).
Uso (no GitHub Actions): python -m fabrica.achar_flux  -> imprime o nome do repositório escolhido."""
import json, os, sys, urllib.request

ORIGINAL = "black-forest-labs/FLUX.1-schnell"


def api(url):
    req = urllib.request.Request(url, headers={"User-Agent": "fabrica"})
    if os.environ.get("HF_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["HF_TOKEN"])
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())


def serve(m):
    nomes = {s["rfilename"] for s in m.get("siblings", [])}
    return ("model_index.json" in nomes and any(n.startswith("transformer/") for n in nomes)
            and any(n.startswith("text_encoder_2/") for n in nomes) and any(n.startswith("vae/") for n in nomes))


def main():
    if os.environ.get("HF_TOKEN"):
        print(ORIGINAL); return
    achados = []
    for busca in ("FLUX.1-schnell", "flux-schnell", "flux.1-schnell"):
        try:
            achados += api(f"https://huggingface.co/api/models?search={busca}&sort=downloads&limit=60")
        except Exception as e:
            print("busca falhou:", e, file=sys.stderr)
    vistos = set()
    for m in sorted(achados, key=lambda x: -(x.get("downloads") or 0)):
        rid = m["id"]
        if rid in vistos or m.get("gated") or m.get("private") or "schnell" not in rid.lower():
            continue
        vistos.add(rid)
        try:
            info = api(f"https://huggingface.co/api/models/{rid}")
        except Exception:
            continue
        if not info.get("gated") and serve(info):
            print(f"cópia aberta escolhida: {rid} ({m.get('downloads')} downloads)", file=sys.stderr)
            print(rid); return
    print("nenhuma cópia aberta achada; tentando o original", file=sys.stderr)
    print(ORIGINAL)


if __name__ == "__main__":
    main()
