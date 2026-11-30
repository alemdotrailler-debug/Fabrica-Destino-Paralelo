"""App da Modal: roda o FLUX.1 schnell numa GPU (plano grátis da Modal: US$ 30 de crédito por mês, sem cartão).

NÃO é importado pela fábrica. O GitHub publica este arquivo na Modal com `modal deploy fabrica/modal_flux.py`
e depois a fábrica chama a classe `Flux` (ver fabrica/nuvem.py).
Secrets no GitHub: MODAL_TOKEN_ID e MODAL_TOKEN_SECRET.
"""
import io
import os

import modal

# Sem cartão cadastrado a Modal não libera a A100: usa a L4 (24 GB) com o FLUX comprimido (4 bits) para caber.
# Com cartão, dá para trocar por "A100-40GB" (mais rápida) no secret/variável MODAL_GPU.
GPU = os.environ.get("MODAL_GPU") or "L4"
# FLUX.1 schnell (licença Apache 2.0, pode ser copiado). O original passou a pedir login no Hugging Face;
# o GitHub procura uma cópia aberta no formato diffusers e passa o nome em FLUX_REPO (ver o workflow).
MODELO = os.environ.get("FLUX_REPO") or "black-forest-labs/FLUX.1-schnell"


def baixar_modelo():
    from huggingface_hub import snapshot_download
    # só o formato do diffusers (ignora os arquivos soltos de 23 GB do topo do repositório)
    snapshot_download(os.environ.get("FLUX_REPO") or MODELO, token=os.environ.get("HF_TOKEN") or None,
                      ignore_patterns=["flux1-schnell.safetensors", "ae.safetensors", "*.md", ".gitattributes",
                                       "*.gguf", "*fp8*", "*.ckpt"])


imagem = (
    modal.Image.debian_slim(python_version="3.11")
    .pip_install("numpy==1.26.4", "torch==2.5.1", "diffusers==0.32.2", "transformers==4.48.3", "accelerate==1.3.0",
                 "sentencepiece", "protobuf", "pillow", "huggingface_hub==0.27.1", "bitsandbytes==0.45.1")
    .env({"FLUX_REPO": MODELO})
    .run_function(baixar_modelo, secrets=[modal.Secret.from_dict({"HF_TOKEN": os.environ.get("HF_TOKEN", "")})])
)

app = modal.App("fabrica-flux", image=imagem)


@app.cls(gpu=GPU, memory=32768, timeout=900, scaledown_window=60, max_containers=1)   # 1 GPU só: economiza o crédito (cada GPU nova gasta ~1-2 min carregando o modelo)
class Flux:
    @modal.enter()
    def carregar(self):
        import torch
        from diffusers import FluxPipeline
        self.torch = torch
        if "A100" in GPU or "H100" in GPU:
            self.pipe = FluxPipeline.from_pretrained(MODELO, torch_dtype=torch.bfloat16).to("cuda")
            return
        # placa de 24 GB: FLUX em 4 bits + codificador de texto em 8 bits (~12 GB no total)
        from diffusers import FluxTransformer2DModel, BitsAndBytesConfig
        from transformers import T5EncoderModel, BitsAndBytesConfig as TBnb
        tr = FluxTransformer2DModel.from_pretrained(
            MODELO, subfolder="transformer", torch_dtype=torch.bfloat16,
            quantization_config=BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                                                   bnb_4bit_compute_dtype=torch.bfloat16))
        t5 = T5EncoderModel.from_pretrained(MODELO, subfolder="text_encoder_2", torch_dtype=torch.bfloat16,
                                            quantization_config=TBnb(load_in_8bit=True))
        self.pipe = FluxPipeline.from_pretrained(MODELO, transformer=tr, text_encoder_2=t5, torch_dtype=torch.bfloat16)
        self.pipe.to("cuda")

    @modal.method()
    def gerar(self, prompt: str, w: int, h: int, passos: int = 4, seed: int = -1) -> bytes:
        """Devolve um JPEG (qualidade 95). Tamanho nativo: 1024x576 (horizontal), 576x1024 (vertical) ou 1024x1024."""
        W, H = (1024, 576) if w > h else ((576, 1024) if h > w else (1024, 1024))
        g = self.torch.Generator("cuda")
        g.manual_seed(seed if seed >= 0 else int.from_bytes(os.urandom(4), "little"))
        im = self.pipe(prompt=prompt[:2000], width=W, height=H, num_inference_steps=max(1, min(8, passos)),
                       guidance_scale=0.0, max_sequence_length=256, generator=g).images[0]
        buf = io.BytesIO()
        im.convert("RGB").save(buf, "JPEG", quality=95)
        return buf.getvalue()
