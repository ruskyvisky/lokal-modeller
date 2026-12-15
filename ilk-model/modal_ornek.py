"""Ücret doğurabilir. modal run modal_ornek.py ile tek çağrı. Web servisi açmaz."""
import modal

app = modal.App("ruskyvisky-ilk-model")
image = modal.Image.debian_slim(python_version="3.11").pip_install(
    "torch>=2.5,<3", "transformers>=4.45,<5", "safetensors"
)


@app.function(image=image, gpu="T4", timeout=600, retries=0, max_containers=1)
def ozetle():
    import time
    import torch
    import transformers
    from transformers import AutoModelForCausalLM, AutoTokenizer

    if not torch.cuda.is_available():
        raise RuntimeError("CUDA GPU görünmüyor. Oturumu ve GPU seçimini kontrol et.")
    model_id = "Qwen/Qwen2.5-1.5B-Instruct"
    mesaj = ("Cumartesi altı kişi seramik atölyesine gelmek istiyoruz. "
             "İkimiz öğrenciyiz. Ne kadar öderiz, yer var mı?\n"
             "Bu mesajı iki cümleyle özetle. Kişi sayılarını koru ve yanıt için "
             "hangi bilgilerin eksik olduğunu yaz.")
    print("GPU:", torch.cuda.get_device_name(0), "Torch:", torch.__version__,
          "Transformers:", transformers.__version__, "Model:", model_id, flush=True)
    basla = time.perf_counter()
    tok = AutoTokenizer.from_pretrained(model_id, trust_remote_code=False)
    model = AutoModelForCausalLM.from_pretrained(
        model_id, torch_dtype=torch.float16, use_safetensors=True,
        trust_remote_code=False).to("cuda:0").eval()
    metin = tok.apply_chat_template([{"role": "user", "content": mesaj}],
                                    tokenize=False, add_generation_prompt=True)
    girdi = tok(metin, add_special_tokens=False, return_tensors="pt").to("cuda:0")
    torch.cuda.synchronize()
    hazir = time.perf_counter()
    with torch.inference_mode():
        sonuc = model.generate(**girdi, max_new_tokens=128, do_sample=False)
    torch.cuda.synchronize()
    bitti = time.perf_counter()
    print("Revizyon:", getattr(model.config, "_commit_hash", None),
          "Aygıt:", model.device, "Tür:", model.dtype)
    print(f"İndirme/yükleme/girdi {hazir-basla:.2f} sn | generate {bitti-hazir:.2f} sn")
    return tok.decode(sonuc[0, girdi.input_ids.shape[1]:], skip_special_tokens=True)


@app.local_entrypoint()
def main():
    print(ozetle.remote())
