# Lokal Modeller • Ruskyvisky

**Canlı web sitesi:** **[ruskyvisky.github.io/lokal-modeller](https://ruskyvisky.github.io/lokal-modeller/)**  
Doğrudan kısayollar: **[VRAM & Token Hesaplayıcı](https://ruskyvisky.github.io/lokal-modeller/#hesaplayici)** · **[Canlı Sözlük (50 + 87 kavram)](https://ruskyvisky.github.io/lokal-modeller/#sozluk)** · [Çevrimdışı tek dosya (Ders 1)](ders-01.html) · [Ders notu](BASLA.md)

Tarayıcıdan doğrudan canlı siteyi açabilir ya da `ders-01.html` dosyasını indirip internet olmadan kullanabilirsin. Ders 2 sayfası `ders-02.html`, görselleri `assets` klasöründen alır. Ok tuşlarıyla konu veya kavram değiştir; **H** ile VRAM/token hesaplayıcıyı, **S** ile 50 kavramlık Ders 1 sözlüğünü ve 87 maddelik seri sözlüğünü aç.

**Hazırlık sürümü.** Seri 6 ders. 3–6 planlanan dersler, konuları değişebilir. Uygulama dosyalarının numaraları ders numarası değildir. Ders 2’deki “Bizim ölçümümüz” kutuları gerçek denemelerdir (Ollama 0.40.19, qwen3.5:4b, RX 580 8 GB). Uygulama dosyalarındaki örnek veriler kurgusaldır.

| Ders | Konu | İlgili materyal |
|---|---|---|
| 1 | Temel kavramlar ve model adını okuma | [Etkileşimli ders](ders-01.html) · [Kullanım](BASLA.md) |
| 2 | Kurulum ve Enter’dan cevaba: token, sampling, prefill, decode, context, KV cache | [Etkileşimli ders](ders-02.html) · [Deney kodları](deneyler/README.md) · [Ollama](01.md) |
| 3 | Aynı modelin dosyaları arasındaki fark | [İki aday](02.md) |
| 4 | Bağlam, bellek ve hız, uzak bilgisayarlar | [Ortak defter](ilk-model/ilk-model.ipynb) · [Platform rehberi](ilk-model/README.md) · [Modal](ilk-model/modal_ornek.py) |
| 5 | Belge okutma ve araç kullanma | [RAG](03.md) · [Hesap örneği](04.md) |
| 6 | İnce ayar ne zaman gerekir? | [Karşılaştırma](05.md) |

[Sözlük](SOZLUK.md) · [Atölye belgeleri](belgeler.txt) · [Cevap anahtarı](kontrol.md) · [Donanım tablosu](donanim.md) · [Python örneği](atolye.py)

**Kod yolu** Python 3.10+ ve çalışan Ollama gerekir. Ek Python paketi yok. ZIP'i açıp bu klasörde terminal aç. Windows komutlarındaki `py -3` yerine Mac ve Linux'ta `python3` kullan. Yalnız yerel modeller seç. Örnek uygulama localhost'a istek gönderir. Bulut özelliklerini kapatma adımı [Ollama rehberinde](01.md). Modeller bu repoya dahil değil. Kullanım koşullarını her modelin kendi kartından kontrol et.
