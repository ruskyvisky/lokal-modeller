# Lokal Modeller • Ruskyvisky

**[1. bölümden başla • Mesaj nereye gidiyor?](BASLA.md)** İlk ders için kurulum gerekmiyor. Bir müşterinin mesajını takip ederek model, uygulama ve bilgisayarın farkını öğreneceksin.

**Hazırlık sürümü.** Aşağıdaki sıra önerilen ders akışıdır. Dosyalar konu bazlıdır, dosya numaraları önceki beş uygulamanın sırasını gösterir. Canlı model ve donanım denemeleri henüz doğrulanmadı. Veriler kurgusal.

| Bölüm | Konu | İlgili materyal |
|---|---|---|
| 1 | Lokal modeller, gelecek ve temel kavramlar | [Kurulumsuz alıştırma](BASLA.md) |
| 2 | Kendi cihazında ilk yanıt | [Ollama](01.md) |
| 3 | Model ve bellek seçimi | [İki aday](02.md) |
| 4 | Colab ve Kaggle | [Ortak defter](ilk-model/ilk-model.ipynb) |
| 5 | Runpod ile GPU kiralama | [Platform rehberi](ilk-model/README.md) |
| 6 | Belgelerle çalışma | [RAG](03.md) |
| 7 | Modelin araç kullanması | [Hesap örneği](04.md) |
| 8 | Modal ile uzaktan çalıştırma | [Fonksiyon](ilk-model/modal_ornek.py) |
| 9 | Ne zaman eğitim gerekir? | Ayrıntılı uygulama henüz hazırlanmadı |
| 10 | İlk ve son sistemi karşılaştırma | [Kontrol](05.md) |

[Sözlük](SOZLUK.md) · [Atölye belgeleri](belgeler.txt) · [Cevap anahtarı](kontrol.md) · [Donanım tablosu](donanim.md) · [Python örneği](atolye.py)

**Kod yolu** Python 3.10+ ve çalışan Ollama gerekir. Ek Python paketi yok. ZIP'i açıp bu klasörde terminal aç. Windows komutlarındaki `py -3` yerine Mac ve Linux'ta `python3` kullan. Yalnız yerel modeller seç. Örnek uygulama localhost'a istek gönderir. Bulut özelliklerini kapatma adımı [Ollama rehberinde](01.md). Modeller bu repoya dahil değil. Kullanım koşullarını her modelin kendi kartından kontrol et.
