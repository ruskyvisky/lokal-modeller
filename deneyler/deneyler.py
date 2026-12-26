"""Ders 02 deneyleri. Ollama açıkken çalışır, ek paket istemez (Python 3.8+).

    py -3 deneyler.py baskent
    py -3 deneyler.py baskent --model gemma4:e2b --kez 20
    py -3 deneyler.py --liste

Mac ve Linux'ta "py -3" yerine "python3" yaz.
Bütün istekler kendi bilgisayarındaki Ollama'ya gider. Model yoksa indirmez, söyler.
"""
import argparse, json, math, os, sys, time, urllib.error, urllib.request
from collections import Counter

try: sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
except AttributeError: pass

SORU = "Türkiye'nin başkenti neresidir? Yalnız şehrin adını yaz."
BOS = "(boş cevap geldi; RAM dolmuş olabilir, açık programları kapatıp yeniden dene)"
A = None  # komut satırı seçenekleri


def istek(yol, govde):
    r = urllib.request.Request(A.adres + "/api/" + yol, json.dumps(govde).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(r, timeout=600) as c: return json.loads(c.read())
    except urllib.error.HTTPError as e:
        m = e.read().decode("utf-8", "replace")
        if e.code == 404: sys.exit(f"{A.model} bilgisayarında yok. Önce: ollama pull {A.model}")
        ipucu = " Model yarıda kapanmış; çoğu zaman RAM dolunca oluyor. Açık programları kapatıp yeniden dene." if e.code == 500 else ""
        sys.exit(f"Ollama hata verdi ({e.code}).{ipucu}\n{m[:200]}")
    except (urllib.error.URLError, ConnectionError):
        sys.exit(f"Ollama'ya ulaşamadım ({A.adres}). Program açık mı?")


def sohbet(mesajlar, dusun=False, uzunluk=200, ctx=4096, tohum=1, sicaklik=0.3, **ek):
    if isinstance(mesajlar, str): mesajlar = [{"role": "user", "content": mesajlar}]
    return istek("chat", {"model": A.model, "messages": mesajlar, "stream": False, "think": dusun, **ek,
                          "options": {"num_ctx": ctx, "num_predict": uzunluk, "temperature": sicaklik, "seed": tohum}})


def ham(metin, uzunluk=40, ctx=4096, **secenek):
    """Chat template olmadan, metni olduğu gibi gönderir."""
    return istek("generate", {"model": A.model, "prompt": metin, "raw": True, "stream": False,
                              "options": {"num_ctx": ctx, "num_predict": uzunluk, "temperature": 0, "seed": 1, **secenek}})


def yazi(r): return (r.get("message", {}).get("content") or r.get("response") or "").strip()
def hiz(r, ad): return r.get(ad + "_count", 0) / max(r.get(ad + "_duration", 0) / 1e9, 1e-9)


def baskent():
    """Aynı soruyu 50 kere sorar, cevapları sayar (sampling)."""
    say = Counter()
    for i in range(1, A.kez + 1):
        c = yazi(sohbet(SORU, uzunluk=8, tohum=i, sicaklik=A.sicaklik)).strip(" .*").split("\n")[0] or "(boş)"
        say[c] += 1
        print(f"\r{i}/{A.kez}", end="", flush=True)
    print(f"\n{A.model} · temperature {A.sicaklik}")
    for c, n in say.most_common(): print(f"  {n:3} kere  {c}")


def olasilik():
    """İlk token için aday listesini gösterir (logprobs)."""
    r = sohbet(SORU, uzunluk=1, sicaklik=0, logprobs=True, top_logprobs=6)
    if not r.get("logprobs"): sys.exit("Bu Ollama sürümü logprobs vermedi. Güncellemeyi dene.")
    for t in r["logprobs"][0]["top_logprobs"]: print(f"  %{100 * math.exp(t['logprob']):5.1f}  {t['token']!r}")


def sablon():
    """Aynı kelimeyi chat template olmadan ve chat template ile gönderir."""
    print("Şablonsuz:", repr("Merhaba" + ham("Merhaba")["response"]))
    r = sohbet("Merhaba", uzunluk=40)
    print("Şablonla :", repr(yazi(r)), f"({r['prompt_eval_count']} token gitti)")


def token():
    """Kelimelerin kaç token tuttuğunu sayar."""
    for s in ["kitap", "kitaplarımızdan", "4817", "Siparişiniz iki gün gecikecek, anlayışınız için teşekkür ederiz.",
              "Your order will be delayed by two days, thank you for your understanding."]:
        print(f"  {ham(s, uzunluk=1)['prompt_eval_count']:3} token  {s}")


def toplama():
    """Altı toplama sorar. --dusun ile reasoning açılır, çok daha uzun sürer."""
    dogru = 0
    T = [(1250, 980, 2400, 1075), (340, 125, 60, 215), (1899, 749, 2350, 415), (12, 7, 30, 5), (4817, 2263, 1590, 908), (150, 275, 90, 410)]
    for t in T:
        r = sohbet("Şu dört sayının toplamı kaç? Yalnız sonucu yaz: " + ", ".join(map(str, t)), dusun=A.dusun,
                   uzunluk=3500 if A.dusun else 20, ctx=8192 if A.dusun else 4096)
        c = yazi(r); ok = str(sum(t)) in c.replace(".", "").replace(",", ""); dogru += ok
        print(f"  {'+'.join(map(str, t)):26} doğrusu {sum(t):5}  model {c or '(bitmedi)':>8}  {'✓' if ok else '✗'}", flush=True)
    print(f"  {dogru}/{len(T)} doğru")


def temperature():
    """Aynı cümleyi üç ayrı sıcaklıkta üçer kere devam ettirir."""
    for t in (0, 0.7, 1.5):
        for s in (1, 2, 3): print(f"  {t:3}  Sabah kahvaltıda bir bardak{ham('Sabah kahvaltıda bir bardak', 8, temperature=t, seed=s)['response']!r}")


def roman():
    """Olmayan bir romanı özetletir (halüsinasyon), sonra kaynaklı bir soru sorar (grounding)."""
    soru = "Sabahattin Ali'nin 'Kuyudaki Saat' romanını iki cümleyle özetle."
    for s in (1, 2): print(f"  {s}. {yazi(sohbet(soru, uzunluk=130, tohum=s)) or BOS}\n")
    m = ("Madde 7. Taraflardan her biri, 45 gün önceden yazılı bildirimde bulunmak kaydıyla sözleşmeyi feshedebilir. "
         "Madde 8. Gecikme hâlinde aylık yüzde 2 faiz uygulanır.")
    print("  Kaynaklı:", yazi(sohbet(m + "\n\nDepozito tutarı ne kadar? Belgede yazmıyorsa 'belgede yok' de.", uzunluk=60)) or BOS)


def dolgu(n, bas=1):
    return " ".join(f"{i}. rafta {i * 7 % 90 + 10} kutu var, kutuların üstünde teslim günü ve gönderen adı yazıyor." for i in range(bas, bas + n))


def olcum():
    """Prefill ve decode hızını ayrı ayrı ölçer."""
    sohbet("Merhaba", uzunluk=1, ctx=8192)
    for n in (10, 40, 80):
        r = sohbet(f"{time.time()} {dolgu(n)}\n\nBu listeyi bir paragrafla anlat.", uzunluk=60, ctx=8192)
        print(f"  {r['prompt_eval_count']:5} token okudu: {r['prompt_eval_duration'] / 1e9:5.1f} sn, {hiz(r, 'prompt_eval'):4.0f} token/sn"
              f"  |  yazma {hiz(r, 'eval'):4.1f} token/sn", flush=True)


def offload():
    """Katmanları ekran kartı ile işlemci arasında bölüp decode hızını ölçer."""
    b = istek("show", {"model": A.model})["model_info"]
    k = next((v for a, v in b.items() if a.endswith("block_count") and "vision" not in a), 32) + 1
    for g in (k, k // 2, 0):
        r = ham(dolgu(8) + " Kısaca:", 50, num_gpu=g)
        print(f"  {g:3}/{k} katman ekran kartında: yazma {hiz(r, 'eval'):4.1f} token/sn", flush=True)


def unutma():
    """Uzayan sohbette ilk mesajdaki numarayı sorar, iki ayrı context uzunluğuyla. Ara cevaplar hazır metin."""
    m = [{"role": "user", "content": "Bugünkü teslimatın sipariş numarası 4817. Bunu aklında tut."}, {"role": "assistant", "content": "Tamam, not ettim."}]
    for i in range(4):
        m += [{"role": "user", "content": "Şu listeyi de oku:\n" + dolgu(45, i * 45 + 1)}, {"role": "assistant", "content": "Okudum, devam edebilirsin."}]
    m += [{"role": "user", "content": "Teslimatın sipariş numarası kaçtı? Yalnız numarayı yaz."}]
    for c in (4096, A.ctx):
        r = sohbet(m, uzunluk=60, ctx=c); print(f"  context {c:6}: {r['prompt_eval_count']:5} token gördü, cevap: {yazi(r)!r}", flush=True)
    t = time.time(); sohbet(m, uzunluk=60, ctx=A.ctx)
    print(f"  Aynı soru ikinci kez: {time.time() - t:.1f} sn (prompt caching; ilkinde prefill {r['prompt_eval_duration'] / 1e9:.1f} sn sürdü)")


DENEY = {f.__name__: f for f in (baskent, olasilik, sablon, token, toplama, temperature, roman, olcum, offload, unutma)}

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Ders 02 deneyleri", formatter_class=argparse.RawDescriptionHelpFormatter,
                                epilog="\n".join(f"  {a:12} {f.__doc__}" for a, f in DENEY.items()))
    p.add_argument("deney", nargs="?", choices=DENEY, metavar="deney")
    p.add_argument("--model", default="qwen3.5:4b")
    p.add_argument("--kez", type=int, default=50, help="baskent: kaç kere sorulsun")
    p.add_argument("--sicaklik", type=float, default=1.0, help="baskent: temperature")
    p.add_argument("--ctx", type=int, default=32768, help="unutma: büyük context uzunluğu")
    p.add_argument("--dusun", action="store_true", help="toplama: reasoning açık")
    p.add_argument("--adres", default=os.environ.get("OLLAMA_ADRES", "http://127.0.0.1:11434"))
    p.add_argument("--liste", action="store_true", help="deneyleri göster")
    A = p.parse_args()
    if A.liste or not A.deney: p.print_help()
    else: DENEY[A.deney]()
