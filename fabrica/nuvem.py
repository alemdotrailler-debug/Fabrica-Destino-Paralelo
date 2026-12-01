"""Gera imagens pela API grátis da Cloudflare (Workers AI, modelo FLUX.1 schnell). Só biblioteca padrão + Pillow.

Precisa de duas variáveis (no GitHub: Settings > Secrets > Actions):
  CF_ACCOUNT_ID  e  CF_API_TOKEN
Plano grátis: cota diária. Quando a cota acaba, levanta CotaAcabou e a fábrica completa com o modelo local.
"""
import base64, io, json, os, random, time, urllib.error, urllib.request

MODELO = "@cf/black-forest-labs/flux-1-schnell"
_ACEITA_TAMANHO = True          # vira False se a API recusar width/height


class CotaAcabou(Exception):
    pass


class ErroNuvem(Exception):
    pass


def _tem_cf():
    return bool(os.environ.get("CF_API_TOKEN") and os.environ.get("CF_ACCOUNT_ID"))


def _tem_together():
    return bool(os.environ.get("TOGETHER_API_KEY"))


def _normalizar_modal():
    """Aceita as chaves da Modal coladas com espaços, com o comando inteiro ou trocadas entre si."""
    import re
    tudo = os.environ.get("MODAL_TOKEN_ID", "") + " " + os.environ.get("MODAL_TOKEN_SECRET", "")
    i, s = re.search(r"ak-[A-Za-z0-9]+", tudo), re.search(r"as-[A-Za-z0-9]+", tudo)
    if i and s:
        os.environ["MODAL_TOKEN_ID"], os.environ["MODAL_TOKEN_SECRET"] = i.group(0), s.group(0)


_normalizar_modal()


def _tem_modal():
    return bool(os.environ.get("MODAL_TOKEN_ID") and os.environ.get("MODAL_TOKEN_SECRET"))


def disponivel():
    return _tem_cf() or _tem_modal() or _tem_together() or bool(os.environ.get("HF_TOKEN")) or _tem_poll() or _tem_freeai() or _tem_nvidia() or _tem_horde()


def _texto(prompt):
    # FLUX entende frase melhor que lista de tags; este prefixo puxa para o visual do canal.
    p = "Colorful anime illustration, cute chibi characters, thick clean outlines, cel shading. " + prompt
    return p[:2000]


def _chamar(corpo):
    base = os.environ.get("CF_API_BASE", "https://api.cloudflare.com/client/v4")     # (CF_API_BASE só para testes)
    url = f"{base}/accounts/{os.environ['CF_ACCOUNT_ID']}/ai/run/{MODELO}"
    req = urllib.request.Request(url, data=json.dumps(corpo).encode(), method="POST", headers={
        "Authorization": "Bearer " + os.environ["CF_API_TOKEN"], "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read().decode())


def _gerar_cf(prompt, w, h, passos=4):
    """Cloudflare Workers AI. Devolve uma imagem PIL (cortada para w:h). Levanta CotaAcabou ou ErroNuvem."""
    global _ACEITA_TAMANHO
    from PIL import Image, ImageOps
    tent = 0
    while True:
        tent += 1
        corpo = {"prompt": _texto(prompt), "steps": max(1, min(8, passos))}
        if _ACEITA_TAMANHO:
            corpo.update(width=1024 if w >= h else 576, height=1024 if h >= w else 576)
        try:
            d = _chamar(corpo)
            res = d.get("result", d) if isinstance(d, dict) else {}
            b64 = res.get("image") if isinstance(res, dict) else None
            if not b64:
                raise ErroNuvem("resposta sem imagem: " + json.dumps(d)[:300])
            im = Image.open(io.BytesIO(base64.b64decode(b64))).convert("RGB")
            if abs(w / h - im.width / im.height) > 0.02:       # ex.: veio quadrado -> corta para 16:9 / 9:16
                alvo = (im.width, round(im.width * h / w)) if w >= h else (round(im.height * w / h), im.height)
                im = ImageOps.fit(im, alvo, Image.LANCZOS)
            return im if im.width >= w else im.resize((w, h), Image.LANCZOS)      # mantém a resolução maior da nuvem
        except urllib.error.HTTPError as e:
            txt = e.read().decode("utf-8", "ignore")
            low = txt.lower()
            if e.code in (401, 403):
                raise ErroNuvem(f"acesso negado ({e.code}): confira o token e o Account ID. {txt[:200]}")
            if e.code == 429:
                if any(k in low for k in ("allocation", "daily", "neurons", "quota")):
                    raise CotaAcabou(txt[:200])
                if tent >= 5:
                    raise ErroNuvem("muitas tentativas (429)")
                time.sleep(15 * tent)
                continue
            if e.code in (400, 422) and _ACEITA_TAMANHO and ("width" in low or "height" in low):
                _ACEITA_TAMANHO = False                       # esta API não aceita tamanho: usa o padrão e corta
                continue
            if e.code >= 500 and tent < 4:
                time.sleep(8 * tent)
                continue
            raise ErroNuvem(f"HTTP {e.code}: {txt[:200]}")
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if tent >= 4:
                raise ErroNuvem(f"rede: {e}")
            time.sleep(8 * tent)


# ---------------------------------------------------------------- Together AI (reserva, mesmo modelo FLUX schnell)
MODELO_TOGETHER = os.environ.get("TOGETHER_MODELO", "black-forest-labs/FLUX.1-schnell-Free")


def _gerar_together(prompt, w, h, passos=4):
    from PIL import Image, ImageOps
    base = os.environ.get("TOGETHER_API_BASE", "https://api.together.xyz/v1")        # (só para testes)
    W, H = (1024, 576) if w > h else ((576, 1024) if h > w else (1024, 1024))
    corpo = {"model": MODELO_TOGETHER, "prompt": _texto(prompt), "width": W, "height": H, "steps": max(1, min(4, passos)),
             "n": 1, "response_format": "b64_json"}
    tent = 0
    while True:
        tent += 1
        req = urllib.request.Request(base + "/images/generations", data=json.dumps(corpo).encode(), method="POST", headers={
            "Authorization": "Bearer " + os.environ["TOGETHER_API_KEY"], "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                d = json.loads(r.read().decode())
            b64 = d["data"][0].get("b64_json")
            if not b64:
                raise ErroNuvem("Together: resposta sem imagem")
            im = Image.open(io.BytesIO(base64.b64decode(b64))).convert("RGB")
            if abs(w / h - im.width / im.height) > 0.02:
                alvo = (im.width, round(im.width * h / w)) if w >= h else (round(im.height * w / h), im.height)
                im = ImageOps.fit(im, alvo, Image.LANCZOS)
            return im if im.width >= w else im.resize((w, h), Image.LANCZOS)
        except urllib.error.HTTPError as e:
            txt = e.read().decode("utf-8", "ignore")
            low = txt.lower()
            if e.code in (401, 403):
                raise ErroNuvem(f"Together: acesso negado ({e.code}). {txt[:160]}")
            if e.code == 402 or any(k in low for k in ("credit", "quota", "limit exceeded", "daily")) and e.code != 429:
                raise CotaAcabou("Together: " + txt[:160])
            if e.code == 429:
                if tent >= 14:      # o plano grátis aceita ~10 imagens/min: as outras fatias esperam a vez
                    raise CotaAcabou("Together: limite de uso (429): " + txt[:120])
                time.sleep(8 + random.random() * 10)
                continue
            if e.code >= 500 and tent < 4:
                time.sleep(8 * tent)
                continue
            raise ErroNuvem(f"Together HTTP {e.code}: {txt[:160]}")
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if tent >= 4:
                raise ErroNuvem(f"Together rede: {e}")
            time.sleep(8 * tent)


# ---------------------------------------------------------------- Modal (FLUX numa GPU; US$ 30 grátis por mês)
_MODAL_OBJ = None


def _gerar_modal(prompt, w, h, passos=4):
    global _MODAL_OBJ
    from PIL import Image, ImageOps
    try:
        import modal
    except ImportError:
        raise ErroNuvem("Modal: biblioteca 'modal' não instalada (pip install modal)")
    ultimo = ""
    for tent in range(1, 4):
        try:
            if _MODAL_OBJ is None:
                _MODAL_OBJ = modal.Cls.from_name(os.environ.get("MODAL_APP", "fabrica-flux"), "Flux")()
            dados = _MODAL_OBJ.gerar.remote(_texto(prompt), w, h, passos)
            im = Image.open(io.BytesIO(dados)).convert("RGB")
            if abs(w / h - im.width / im.height) > 0.02:
                alvo = (im.width, round(im.width * h / w)) if w >= h else (round(im.height * w / h), im.height)
                im = ImageOps.fit(im, alvo, Image.LANCZOS)
            return im if im.width >= w else im.resize((w, h), Image.LANCZOS)
        except Exception as e:          # a Modal levanta vários tipos de erro; classificamos pelo texto
            ultimo = f"{type(e).__name__}: {e}"
            low = ultimo.lower()
            if any(k in low for k in ("billing", "credit", "insufficient", "quota", "spend limit", "payment")):
                raise CotaAcabou("Modal: " + ultimo[:200])
            if any(k in low for k in ("authentication", "unauthorized", "invalid token", "token id", "not found", "no app")):
                raise ErroNuvem("Modal: acesso negado ou app não publicado (" + ultimo[:160] + ")")
            time.sleep(10 * tent)
    raise ErroNuvem("Modal: " + ultimo[:200])


# ---------------------------------------------------------------- Hugging Face ZeroGPU (grátis, conta sem cartão)
# Usa um Space público do FLUX.1 schnell numa GPU compartilhada; a conta grátis tem alguns minutos de GPU por dia.
ESPACOS_HF = [e.strip() for e in os.environ.get("HF_ESPACOS", "black-forest-labs/FLUX.1-schnell").split(",") if e.strip()]
_HF = {}


def _tem_hf():
    return bool(os.environ.get("HF_TOKEN"))


def _cliente_hf(espaco):
    if espaco not in _HF:
        from gradio_client import Client
        try:
            _HF[espaco] = Client(espaco, token=os.environ["HF_TOKEN"], verbose=False)
        except TypeError:                                   # versões antigas do gradio_client
            _HF[espaco] = Client(espaco, hf_token=os.environ["HF_TOKEN"], verbose=False)
    return _HF[espaco]


def _gerar_hf(prompt, w, h, passos=4):
    from PIL import Image, ImageOps
    W, H = (1024, 576) if w > h else ((576, 1024) if h > w else (1024, 1024))
    ultimo = ""
    for espaco in ESPACOS_HF:
        for tent in range(1, 4):
            try:
                res = _cliente_hf(espaco).predict(prompt=_texto(prompt), seed=0, randomize_seed=True, width=W, height=H,
                                                 num_inference_steps=max(1, min(8, passos)), api_name="/infer")
                arq = res[0] if isinstance(res, (list, tuple)) else res
                if isinstance(arq, dict):
                    arq = arq.get("path") or arq.get("url")
                im = Image.open(arq).convert("RGB")
                if abs(w / h - im.width / im.height) > 0.02:
                    alvo = (im.width, round(im.width * h / w)) if w >= h else (round(im.height * w / h), im.height)
                    im = ImageOps.fit(im, alvo, Image.LANCZOS)
                return im if im.width >= w else im.resize((w, h), Image.LANCZOS)
            except Exception as e:
                ultimo = f"{type(e).__name__}: {e}"
                low = ultimo.lower()
                if "quota" in low or "exceeded" in low:
                    raise CotaAcabou("Hugging Face: cota diária de GPU acabou (" + ultimo[:160] + ")")
                if any(k in low for k in ("401", "unauthorized", "invalid token", "invalid credentials")):
                    raise ErroNuvem("Hugging Face: acesso negado (" + ultimo[:160] + ")")
                _HF.pop(espaco, None)
                time.sleep(6 * tent)
    raise ErroNuvem("Hugging Face: " + ultimo[:200])


# ---------------------------------------------------------------- Pollinations (FLUX, grátis; com conta: sem marca d'água)
def _tem_poll():
    return bool(os.environ.get("POLLINATIONS_TOKEN"))


def _gerar_poll(prompt, w, h, passos=4):
    from PIL import Image, ImageOps
    import urllib.parse
    W, H = (1024, 576) if w > h else ((576, 1024) if h > w else (1024, 1024))
    tok = os.environ["POLLINATIONS_TOKEN"].strip()
    q = urllib.parse.quote(_texto(prompt)[:1500], safe="")
    par = urllib.parse.urlencode(dict(model="flux", width=W, height=H, nologo="true", private="true",
                                      seed=random.randint(1, 2**31 - 1)))
    urls = [os.environ.get("POLLINATIONS_URL", "https://gen.pollinations.ai/image/") + q + "?" + par,
            "https://image.pollinations.ai/prompt/" + q + "?" + par + "&token=" + urllib.parse.quote(tok)]
    ultimo = ""
    for tent in range(1, 9):
        url = urls[0] if tent % 2 else urls[1]
        req = urllib.request.Request(url, headers={"Authorization": "Bearer " + tok, "User-Agent": "fabrica-destino"})
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                dados, tipo = r.read(), r.headers.get("Content-Type", "")
            if not tipo.startswith("image") or len(dados) < 10000:
                raise ErroNuvem(f"Pollinations: resposta sem imagem ({tipo}, {len(dados)} bytes)")
            im = Image.open(io.BytesIO(dados)).convert("RGB")
            if abs(w / h - im.width / im.height) > 0.02:
                alvo = (im.width, round(im.width * h / w)) if w >= h else (round(im.height * w / h), im.height)
                im = ImageOps.fit(im, alvo, Image.LANCZOS)
            return im if im.width >= w else im.resize((w, h), Image.LANCZOS)
        except urllib.error.HTTPError as e:
            txt = e.read().decode("utf-8", "ignore")[:200]
            ultimo = f"HTTP {e.code}: {txt}"
            if e.code in (401, 403) and tent >= 2:
                raise ErroNuvem("Pollinations: acesso negado (" + ultimo + ")")
            if e.code == 402:
                raise CotaAcabou("Pollinations: " + ultimo)
            time.sleep(16 + random.random() * 10)            # fila: ~1 imagem a cada 15 s
        except (urllib.error.URLError, TimeoutError, ConnectionError, ErroNuvem, OSError) as e:
            ultimo = str(e)[:200]
            time.sleep(10 * min(tent, 3))
    raise ErroNuvem("Pollinations: " + ultimo)


# ---------------------------------------------------------------- utilitário: acha a imagem em qualquer resposta JSON
def _imagem_de_json(d):
    """Procura base64 ou URL de imagem em qualquer formato de resposta (data[0].b64_json, artifacts[0].base64, url...)."""
    from PIL import Image
    pilha = [d]
    while pilha:
        x = pilha.pop()
        if isinstance(x, dict):
            for k in ("b64_json", "base64", "image", "image_base64", "b64"):
                v = x.get(k)
                if isinstance(v, str) and len(v) > 1000:
                    v = v.split(",", 1)[1] if v.startswith("data:") else v
                    return Image.open(io.BytesIO(base64.b64decode(v))).convert("RGB")
            for k in ("url", "image_url", "output"):
                v = x.get(k)
                if isinstance(v, str) and v.startswith("http"):
                    req = urllib.request.Request(v, headers={"User-Agent": "fabrica-destino"})
                    with urllib.request.urlopen(req, timeout=120) as r:
                        return Image.open(io.BytesIO(r.read())).convert("RGB")
            pilha += list(x.values())
        elif isinstance(x, list):
            pilha += x
    raise ErroNuvem("resposta sem imagem: " + json.dumps(d)[:200])


def _ajustar(im, w, h):
    from PIL import Image, ImageOps
    if abs(w / h - im.width / im.height) > 0.02:
        alvo = (im.width, round(im.width * h / w)) if w >= h else (round(im.height * w / h), im.height)
        im = ImageOps.fit(im, alvo, Image.LANCZOS)
    return im if im.width >= w else im.resize((w, h), Image.LANCZOS)


def _post_json(url, corpo, chave, nome, extra=None, espera=90):
    """POST com tentativas; classifica cota (CotaAcabou) e acesso negado (ErroNuvem)."""
    ultimo = ""
    for tent in range(1, 5):
        h = {"Authorization": "Bearer " + chave, "Content-Type": "application/json", "Accept": "application/json",
             "User-Agent": "fabrica-destino"}
        h.update(extra or {})
        req = urllib.request.Request(url, data=json.dumps(corpo).encode(), method="POST", headers=h)
        try:
            with urllib.request.urlopen(req, timeout=espera) as r:
                corpo_r = r.read().decode()
                if r.status == 202:                       # NVIDIA: pedido na fila; consulta até ficar pronto
                    return _nvcf_esperar(r.headers.get("NVCF-REQID"), chave, espera)
                return json.loads(corpo_r)
        except urllib.error.HTTPError as e:
            txt = e.read().decode("utf-8", "ignore")[:300]
            low = txt.lower()
            ultimo = f"HTTP {e.code}: {txt}"
            if e.code in (401, 403) and not any(k in low for k in ("credit", "quota", "limit")):
                raise ErroNuvem(f"{nome}: acesso negado ({ultimo[:160]})")
            if e.code == 402 or any(k in low for k in ("insufficient", "credits", "quota", "exceeded", "balance", "tokens left")):
                raise CotaAcabou(f"{nome}: {ultimo[:160]}")
            if e.code in (400, 422):
                raise ErroNuvem(f"{nome}: pedido recusado ({ultimo[:200]})")
            time.sleep(10 * tent + random.random() * 5)
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            ultimo = str(e)
            if tent >= 2 and "timed out" in ultimo:
                # serviço não responde: pula este provedor no resto do lote em vez de perder minutos por imagem
                raise CotaAcabou(f"{nome}: sem resposta ({ultimo[:120]})")
            time.sleep(8 * tent)
    raise ErroNuvem(f"{nome}: {ultimo[:200]}")


def _nvcf_esperar(reqid, chave, espera):
    """Fila da NVIDIA (resposta 202): consulta o status até a imagem ficar pronta."""
    if not reqid:
        raise ErroNuvem("NVIDIA: resposta 202 sem NVCF-REQID")
    url = "https://api.nvcf.nvidia.com/v2/nvcf/pexec/status/" + reqid
    for _ in range(40):
        req = urllib.request.Request(url, headers={"Authorization": "Bearer " + chave, "Accept": "application/json",
                                                   "NVCF-POLL-SECONDS": "30"})
        with urllib.request.urlopen(req, timeout=espera) as r:
            if r.status == 200:
                return json.loads(r.read().decode())
        time.sleep(3)
    raise ErroNuvem("NVIDIA: fila não terminou")


# ---------------------------------------------------------------- Free.ai (FLUX schnell; ~30 imagens grátis por dia)
def _tem_freeai():
    return bool(os.environ.get("FREEAI_API_KEY"))


def _gerar_freeai(prompt, w, h, passos=4):
    W, H = (1024, 576) if w > h else ((576, 1024) if h > w else (1024, 1024))
    url = os.environ.get("FREEAI_URL", "https://api.free.ai/v1/image/generate/")
    corpo = {"model": os.environ.get("FREEAI_MODELO", "flux-schnell"), "prompt": _texto(prompt)[:1500],
             "width": W, "height": H, "size": f"{W}x{H}", "n": 1}
    d = _post_json(url, corpo, os.environ["FREEAI_API_KEY"].strip(), "Free.ai")
    return _ajustar(_imagem_de_json(d), w, h)


# ---------------------------------------------------------------- NVIDIA (FLUX schnell; 1.000 créditos grátis no cadastro)
def _tem_nvidia():
    return bool(os.environ.get("NVIDIA_API_KEY"))


def _gerar_nvidia(prompt, w, h, passos=4):
    W, H = (1344, 768) if w > h else ((768, 1344) if h > w else (1024, 1024))
    url = os.environ.get("NVIDIA_URL", "https://ai.api.nvidia.com/v1/genai/black-forest-labs/flux.1-schnell")
    corpo = {"prompt": _texto(prompt)[:1500], "width": W, "height": H, "steps": max(1, min(4, passos))}
    d = _post_json(url, corpo, os.environ["NVIDIA_API_KEY"].strip(), "NVIDIA",
                   extra={"NVCF-POLL-SECONDS": "60"}, espera=int(os.environ.get("NVIDIA_ESPERA", "300")))
    return _ajustar(_imagem_de_json(d), w, h)


# ---------------------------------------------------------------- AI Horde (grátis, voluntários; fila por "kudos")
HORDE_MODELOS = [m.strip() for m in os.environ.get(
    "HORDE_MODELOS", "Flux.1-Schnell fp8 (Compact),AlbedoBase XL (SDXL)").split(",") if m.strip()]


def _tem_horde():
    return bool(os.environ.get("AI_HORDE_KEY"))


def _gerar_horde(prompt, w, h, passos=4):
    base = "https://aihorde.net/api/v2"
    chave = os.environ["AI_HORDE_KEY"].strip()
    W, H = (1024, 576) if w > h else ((576, 1024) if h > w else (1024, 1024))
    flux = "flux" in HORDE_MODELOS[0].lower()
    corpo = {"prompt": _texto(prompt)[:1000], "nsfw": False, "censor_nsfw": True, "r2": True,
             "models": HORDE_MODELOS,
             "params": {"width": W, "height": H, "n": 1, "steps": 4 if flux else 25,
                        "cfg_scale": 1 if flux else 6, "sampler_name": "k_euler"}}
    cab = {"apikey": chave, "Client-Agent": "fabrica-destino:1.0:github", "Content-Type": "application/json"}
    req = urllib.request.Request(base + "/generate/async", data=json.dumps(corpo).encode(), headers=cab, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            jid = json.loads(r.read().decode())["id"]
    except urllib.error.HTTPError as e:
        txt = e.read().decode("utf-8", "ignore")[:200]
        if e.code in (401, 403):
            raise ErroNuvem("AI Horde: acesso negado (" + txt + ")")
        if e.code == 429 or "kudos" in txt.lower():
            raise CotaAcabou("AI Horde: " + txt)
        raise ErroNuvem(f"AI Horde: HTTP {e.code} {txt}")
    limite = time.time() + int(os.environ.get("HORDE_ESPERA", "900"))      # até 15 min por imagem na fila
    while time.time() < limite:
        time.sleep(8)
        with urllib.request.urlopen(urllib.request.Request(base + "/generate/check/" + jid, headers=cab), timeout=30) as r:
            st = json.loads(r.read().decode())
        if st.get("faulted") or not st.get("is_possible", True):
            raise ErroNuvem("AI Horde: nenhum computador disponível para esse modelo")
        if st.get("done"):
            with urllib.request.urlopen(urllib.request.Request(base + "/generate/status/" + jid, headers=cab), timeout=60) as r:
                res = json.loads(r.read().decode())
            gens = res.get("generations") or []
            if not gens:
                raise ErroNuvem("AI Horde: terminou sem imagem")
            return _ajustar(_imagem_de_json({"url": gens[0].get("img")}), w, h)
    try:
        urllib.request.urlopen(urllib.request.Request(base + "/generate/status/" + jid, headers=cab, method="DELETE"), timeout=30)
    except Exception:
        pass
    raise CotaAcabou("AI Horde: fila longa demais (passou do tempo de espera)")


# ---------------------------------------------------------------- cadeia de provedores
ULTIMO = ""          # nome do provedor que gerou a última imagem
_ESGOTADOS = set()
# ordem: primeiro as cotas que renovam todo dia; a NVIDIA (pacote único) fica de reserva
_PROVEDORES = (("Cloudflare", _tem_cf, _gerar_cf), ("HuggingFace", _tem_hf, _gerar_hf), ("FreeAI", _tem_freeai, _gerar_freeai),
               ("Pollinations", _tem_poll, _gerar_poll), ("AIHorde", _tem_horde, _gerar_horde), ("NVIDIA", _tem_nvidia, _gerar_nvidia), ("Modal", _tem_modal, _gerar_modal),
               ("Together", _tem_together, _gerar_together))


def gerar(prompt, w, h, passos=4):
    """Tenta a Cloudflare; se a cota diária acabar, a Modal (FLUX em GPU); por último a Together. Mesmo modelo, mesmo visual."""
    global ULTIMO
    erros = []
    so = [x.strip() for x in os.environ.get("FABRICA_PROVEDORES", "").split(",") if x.strip()]   # teste: só estes
    for nome, tem, fn in _PROVEDORES:
        if nome in _ESGOTADOS or not tem() or (so and nome not in so):
            continue
        try:
            im = fn(prompt, w, h, passos)
            ULTIMO = nome
            return im
        except CotaAcabou as e:
            _ESGOTADOS.add(nome)
            erros.append(f"{nome}: {e}")
        except ErroNuvem as e:
            erros.append(f"{nome}: {e}")
            if "acesso negado" in str(e):
                _ESGOTADOS.add(nome)
    ativos = [n for n, t, _ in _PROVEDORES if t()]
    if ativos and all(n in _ESGOTADOS for n in ativos):
        raise CotaAcabou(" | ".join(erros) or "cota esgotada em: " + ", ".join(ativos))
    raise ErroNuvem(" | ".join(erros) or "nenhum provedor configurado")
