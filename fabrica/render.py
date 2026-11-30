"""Edição: câmera em movimento em cada imagem (zoom, deslize, impacto), flash e tremor, legendas e áudio."""
import math, os, random, subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageFilter, ImageEnhance
from fabrica.comum import FONTES, log

FPS = 24
MOVIMENTOS = ["in", "out", "esq", "dir", "in_cima", "in_baixo"]


def _suave(p):
    return p * p * (3 - 2 * p)


def preparar_imagem(caminho, W, H, fator=1.25):
    """Amplia a imagem gerada (768x432) para um pouco mais que a tela, com nitidez leve e vinheta.
    Se a proporção não bate (ex.: imagem horizontal do vídeo longo reaproveitada num Short vertical),
    a imagem fica inteira no meio, sobre uma cópia dela desfocada que preenche a tela."""
    im = Image.open(caminho).convert("RGB")
    alvo = (int(W * fator), int(H * fator))
    if abs(im.width / im.height - W / H) > 0.15:
        from PIL import ImageOps
        fundo = ImageOps.fit(im, alvo, Image.LANCZOS).filter(ImageFilter.GaussianBlur(28))
        fundo = ImageEnhance.Brightness(fundo).enhance(0.7)
        esc = min(alvo[0] / im.width, alvo[1] / im.height) * (1.0 if W > H else 1.18)
        frente = im.resize((int(im.width * esc), int(im.height * esc)), Image.LANCZOS)
        fundo.paste(frente, ((alvo[0] - frente.width) // 2, (alvo[1] - frente.height) // 2 - int(alvo[1] * 0.04)))
        im = fundo
    else:
        im = im.resize(alvo, Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=2.2, percent=110, threshold=2))
    im = ImageEnhance.Color(im).enhance(1.08)
    # vinheta suave
    mask = Image.radial_gradient("L").resize(alvo)          # 0 no centro, 255 nas bordas
    mask = mask.point(lambda v: int(max(0, v - 120) * 0.55))
    escuro = Image.new("RGB", alvo, (0, 0, 0))
    return Image.composite(escuro, im, mask)


class Particulas:
    """Animação por cima da imagem (o "mundo vivo" do vídeo): brasas, chuva, neve, poeira, bolhas, folhas, cinzas.
    Escolhida por bloco no roteiro: fx="brasas" (ou "chuva", "neve", "poeira", "bolhas", "folhas", "cinzas", "faiscas")."""
    TIPOS = {
        #          qtd, vel(px/s em 1080p), tamanho, cor, deriva lateral, forma
        "brasas":  (55, -90, (4, 9), (255, 150, 40), 30, "ponto"),
        "faiscas": (60, -260, (2, 4), (255, 230, 120), 80, "ponto"),
        "cinzas":  (50, 45, (2, 5), (190, 185, 180), 25, "ponto"),
        "poeira":  (40, -12, (2, 4), (255, 236, 190), 14, "ponto"),
        "neve":    (90, 85, (3, 7), (245, 248, 255), 30, "ponto"),
        "chuva":   (140, 1500, (16, 30), (180, 205, 235), -120, "risco"),
        "bolhas":  (22, -55, (6, 16), (200, 235, 255), 10, "bolha"),
        "folhas":  (18, 70, (8, 14), (120, 170, 60), 60, "folha"),
    }

    def __init__(self, tipo, W, H, semente=3):
        self.ok = tipo in self.TIPOS
        if not self.ok:
            return
        self.qtd, self.vel, self.tam, self.cor, self.deriva, self.forma = self.TIPOS[tipo]
        r = random.Random(semente)
        e = H / 1080
        self.W, self.H, self.e = W, H, e
        self.p = [(r.uniform(0, W), r.uniform(0, H), r.uniform(0.6, 1.4), r.uniform(*self.tam) * e, r.uniform(0, 6.28))
                  for _ in range(self.qtd)]

    def desenhar(self, fr, seg):
        if not self.ok:
            return fr
        from PIL import ImageDraw
        d = ImageDraw.Draw(fr)
        W, H, e = self.W, self.H, self.e
        for (x0, y0, v, t, fase) in self.p:
            y = (y0 + self.vel * v * e * seg) % (H + 40) - 20
            x = (x0 + self.deriva * e * seg * v + math.sin(seg * 1.3 * v + fase) * 18 * e) % (W + 40) - 20
            if self.forma == "ponto":
                brilho = 0.55 + 0.45 * math.sin(seg * 4 * v + fase)
                c = tuple(int(k * brilho + 40 * (1 - brilho)) for k in self.cor)
                d.ellipse([x - t / 2, y - t / 2, x + t / 2, y + t / 2], fill=c)
            elif self.forma == "risco":
                d.line([(x, y), (x + self.deriva * e * 0.012, y + t)], fill=self.cor, width=max(1, int(2 * e)))
            elif self.forma == "bolha":
                d.ellipse([x - t, y - t, x + t, y + t], outline=self.cor, width=max(1, int(2 * e)))
                d.ellipse([x - t * 0.4, y - t * 0.55, x - t * 0.1, y - t * 0.25], fill=(255, 255, 255))
            else:
                a = seg * 2 * v + fase
                dx, dy = math.cos(a) * t, math.sin(a) * t * 0.45
                d.polygon([(x - dx, y - dy), (x + dy * 0.6, y - dx * 0.3), (x + dx, y + dy), (x - dy * 0.6, y + dx * 0.3)],
                          fill=self.cor)
        return fr


def _caixa(Sw, Sh, W, H, mov, p, shake):
    z0, z1 = {"in": (1.0, 1.15), "out": (1.15, 1.0), "esq": (1.07, 1.07), "dir": (1.07, 1.07),
              "in_cima": (1.0, 1.14), "in_baixo": (1.0, 1.14), "punch": (1.0, 1.22)}[mov]
    z = z0 + (z1 - z0) * p
    cw, ch = Sw / z, Sh / z
    folga_x, folga_y = Sw - cw, Sh - ch
    cx, cy = folga_x / 2, folga_y / 2
    if mov == "esq":
        cx = folga_x * (1 - p)
    elif mov == "dir":
        cx = folga_x * p
    elif mov == "in_cima":
        cy = folga_y * (1 - p) * 0.8
    elif mov == "in_baixo":
        cy = folga_y * (0.2 + 0.8 * p)
    cx = min(max(0, cx + shake[0]), folga_x)
    cy = min(max(0, cy + shake[1]), folga_y)
    return (cx, cy, cx + cw, cy + ch)


def renderizar(cenas, tempos, pasta_img, W, H, ass, audio_wav, saida_mp4, pasta, vertical=False):
    total = tempos[-1]["t1"]
    n_frames = int(round(total * FPS))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", audio_wav,
           "-vf", f"ass={ass}:fontsdir={FONTES},fade=t=in:st=0:d=0.5,fade=t=out:st={total-1.5:.2f}:d=1.5",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS),
           "-c:a", "aac", "-b:a", "160k", "-shortest", saida_mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    rnd = random.Random(11)
    pool = ThreadPoolExecutor(max_workers=os.cpu_count() or 2)
    branco = Image.new("RGB", (W, H), (255, 255, 255))
    # "tomadas": cenas seguidas com a mesma imagem (linhas com "+") viram um movimento de câmera contínuo
    tomadas, i = [], 0
    while i < len(cenas):
        j = i + 1
        while j < len(cenas) and cenas[j].get("img", cenas[j]["id"]) == cenas[i].get("img", cenas[i]["id"]):
            j += 1
        tomadas.append((i, j))
        i = j
    fx_cache = {}
    for ti, (i, j) in enumerate(tomadas):
        f0 = int(round(tempos[i]["t0"] * FPS))
        f1 = n_frames if j == len(cenas) else int(round(tempos[j - 1]["t1"] * FPS))
        n = max(1, f1 - f0)
        c = cenas[i]
        src = preparar_imagem(os.path.join(pasta_img, c.get("img", c["id"]) + ".jpg"), W, H)
        Sw, Sh = src.size
        mov = "punch" if "BOOM" in c["eventos"] else MOVIMENTOS[(ti + rnd.randint(0, 2)) % len(MOVIMENTOS)]
        if j - i > 1 and mov == "punch":
            mov = "in"                                    # tomada longa: zoom lento em vez do soco
        # momentos de impacto dentro da tomada (segundos desde o início dela)
        impactos = [(tempos[k]["t0"] - tempos[i]["t0"], "BOOM" in cenas[k]["eventos"])
                    for k in range(i, j) if "BOOM" in cenas[k]["eventos"] or "FLASH" in cenas[k]["eventos"]]
        fxn = c.get("fx")
        if fxn and fxn not in fx_cache:
            fx_cache[fxn] = Particulas(fxn, W, H, semente=len(fx_cache) + 3)
        fx = fx_cache.get(fxn)
        ruidos = [(rnd.uniform(-1, 1), rnd.uniform(-1, 1)) for _ in range(n)]
        t_abs0 = f0 / FPS

        def quadro(k):
            p = _suave(k / max(1, n - 1))
            seg = k / FPS
            sh, fl = (0, 0), 0.0
            for (ti0, boom) in impactos:
                ds = seg - ti0
                if ds < 0:
                    continue
                if boom:
                    amp = (Sw * 0.012) * math.exp(-ds * 6)
                    sh = (sh[0] + ruidos[k][0] * amp, sh[1] + ruidos[k][1] * amp)
                if ds < 0.28:
                    fl = max(fl, 0.65 * (1 - ds / 0.28))
            fr = src.resize((W, H), Image.BICUBIC, box=_caixa(Sw, Sh, W, H, mov, p, sh))
            if fx:
                fr = fx.desenhar(fr, t_abs0 + seg)
            if fl > 0:
                fr = Image.blend(fr, branco, fl)
            return fr.tobytes()

        for k0 in range(0, n, 32):
            for b in pool.map(quadro, range(k0, min(n, k0 + 32))):
                proc.stdin.write(b)
        if ti % 10 == 0:
            log(f"edição: tomada {ti+1}/{len(tomadas)} (cena {i+1}/{len(cenas)})")
    proc.stdin.close()
    proc.wait()
    pool.shutdown()
    if proc.returncode != 0:
        raise RuntimeError("ffmpeg falhou")
    return saida_mp4
