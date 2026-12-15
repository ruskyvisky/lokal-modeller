"""Lokal Modeller dersleri. Python 3.10+, yalnız standart kütüphane."""
import argparse
import json
import math
import time
from pathlib import Path
from urllib.request import Request, build_opener, ProxyHandler

SORU = ("Cumartesi altı kişi seramik atölyesine gelmek istiyoruz. "
        "İkimiz öğrenciyiz. Ne kadar öderiz, yer var mı?")
BILGI = dict(kisi=6, ogrenci=2, hafta_sonu=True)
HTTP = build_opener(ProxyHandler({}))


def istek(yol, veri):
    req = Request("http://127.0.0.1:11434/api/" + yol,
                  json.dumps(veri).encode(), {"Content-Type": "application/json"})
    return HTTP.open(req, timeout=300)


def api(yol, **veri):
    with istek(yol, veri) as cevap:
        return json.load(cevap)


def hesap(kisi, ogrenci, hafta_sonu):
    return kisi * 500 - (0 if hafta_sonu else ogrenci * 100)


def olc(ayar):
    mesaj = SORU + " Bu mesajı iki cümleyle özetle. Kişi sayılarını koru ve yanıt için hangi bilgilerin eksik olduğunu yaz."
    basla = time.perf_counter()
    ilk = None
    son = {}
    with istek("chat", dict(**ayar, stream=True, messages=[kullanici(mesaj)])) as akis:
        for satir in akis:
            if not satir.strip():
                continue
            son = json.loads(satir)
            if "error" in son:
                raise ValueError(son["error"])
            parca = son.get("message", {}).get("content", "")
            if ilk is None and parca.strip():
                ilk = time.perf_counter() - basla
            print(parca, end="", flush=True)
    if ilk is None or not son.get("done") or not son.get("eval_duration"):
        raise ValueError("Yanıt veya süre eksik.")
    hiz = son["eval_count"] * 1e9 / son["eval_duration"]
    print(f"\nİlk metin {ilk:.2f} sn | {hiz:.2f} tok/sn | toplam {time.perf_counter()-basla:.2f} sn")


def kullanici(metin):
    return {"role": "user", "content": metin}


def benzerlik(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True)) / (math.hypot(*a)*math.hypot(*b))


def ara(ayar, belgeler):
    vektorler = api("embed", model="embeddinggemma", input=[SORU] + belgeler)["embeddings"]
    puanlar = [(benzerlik(vektorler[0], v), b)
               for v, b in zip(vektorler[1:], belgeler, strict=True)]
    kaynak = "\n".join(b for _, b in sorted(puanlar, reverse=True)[:2])
    print(kaynak)
    mesaj = kaynak + "\n" + SORU + " Yalnız verilen satırlara dayan. Satır kodu ver. Bilinmeyeni belirt."
    print(api("chat", **ayar, messages=[kullanici(mesaj)], stream=False)["message"]["content"])


def arac(ayar, belgeler):
    alanlar = {k: {"type": "boolean" if k == "hafta_sonu" else "integer"} for k in BILGI}
    tanim = {"type": "function", "function": {
        "name": "hesap", "description": "Atölye toplam ücretini TL olarak hesapla",
        "parameters": {"type": "object", "properties": alanlar, "required": list(alanlar)}}}
    mesajlar = [kullanici("\n".join(belgeler[:2]) + "\n" + SORU + " hesap aracını çağır.")]
    cevap = api("chat", **ayar, messages=mesajlar, tools=[tanim], stream=False)["message"]
    print(cevap)
    cagrilar = cevap.get("tool_calls") or []
    if len(cagrilar) != 1:
        raise ValueError("Tek bir araç çağrısı bekleniyordu.")
    fn = cagrilar[0]["function"]
    veri = fn["arguments"]
    if (fn["name"] != "hesap" or veri != BILGI or
            any(type(veri[k]) is not type(v) for k, v in BILGI.items())):
        raise ValueError("Araç veya değerler örnekle uyuşmadı. Hesap durduruldu.")
    tutar = str(hesap(**veri)) + " TL"
    print("Programın sonucu", tutar)
    mesajlar.extend([cevap, {"role": "tool", "tool_name": "hesap", "content": tutar}])
    print(api("chat", **ayar, messages=mesajlar, stream=False)["message"]["content"])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("ders", choices=["hesap", "olc", "ara", "arac"])
    p.add_argument("model", nargs="?", default="qwen2.5:1.5b")
    p.add_argument("--context", type=int, default=2048)
    p.add_argument("--yeni", action="store_true")
    a = p.parse_args()
    if a.ders == "hesap":
        print(hesap(4, 1, False) if a.yeni else hesap(**BILGI), "TL")
        return
    if "cloud" in a.model.lower() or a.context <= 0:
        p.error("Yerel model ve pozitif context seç.")
    ayar = dict(model=a.model, options={"temperature": 0, "num_ctx": a.context})
    if a.ders == "olc":
        return olc(ayar)
    satirlar = Path(__file__).with_name("belgeler.txt").read_text(encoding="utf-8").splitlines()
    belgeler = [s for s in satirlar if " | GÜNCEL | " in s]
    (ara if a.ders == "ara" else arac)(ayar, belgeler)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, ZeroDivisionError) as hata:
        raise SystemExit(f"İşlem tamamlanamadı. Model etiketini ve Ollama'yı kontrol et. {hata}")
