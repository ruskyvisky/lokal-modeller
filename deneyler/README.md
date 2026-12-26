# Ders 2 deneyleri

[Ders 2 sayfası](../ders-02.html) · [Dosyayı indir](deneyler.py)

Python 3.8+ ve açık Ollama yeterli, ek paket yok. İstekler yalnız kendi bilgisayarındaki Ollama'ya gider.

```
ollama pull qwen3.5:4b
py -3 deneyler.py baskent
```

Mac ve Linux'ta `python3 deneyler.py baskent`. Başka model için sona `--model gemma4:e2b` gibi ekle.

| Komut | Ne yapıyor | Terim |
|---|---|---|
| `baskent` | Aynı soruyu 50 kere sorar, cevapları sayar (`--kez 20` ile azalt) | Sampling |
| `olasilik` | İlk token için aday listesini gösterir | Logprobs |
| `sablon` | "Merhaba"yı şablonsuz ve şablonla gönderir | Base, chat template |
| `token` | Kelimelerin kaç token tuttuğunu sayar | Tokenizer |
| `toplama` | Altı toplama sorar (`--dusun` ile reasoning açık) | Reasoning |
| `temperature` | Aynı cümleyi üç sıcaklıkta devam ettirir | Temperature |
| `roman` | Olmayan romanı özetletir, sonra kaynaklı soru sorar | Halüsinasyon, grounding |
| `olcum` | Okuma ve yazma hızını ayrı ölçer | Prefill, decode |
| `offload` | Katmanları işlemciye kaydırıp hızı ölçer | Offload |
| `unutma` | Uzayan sohbette ilk mesajdaki numarayı sorar | Context window, prompt caching |

Sayılar modele, sürüme ve donanıma göre değişir. Sendeki sonuç videodakinden farklı çıkabilir.

`baskent` her soruda sırayla 1, 2, 3 diye giden tohumlar kullanır, yani aynı kurulumda sonuç büyük ölçüde tekrar eder. `unutma` deneyinde ara cevaplar hazır metindir, son cevabı model yazar.
