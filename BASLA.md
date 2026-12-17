# Ders 1 · Lokal modeller

**[Canlı web sitesi](https://ruskyvisky.github.io/lokal-modeller/)** · **[VRAM Hesaplayıcı](https://ruskyvisky.github.io/lokal-modeller/#hesaplayici)** · **[Canlı Sözlük](https://ruskyvisky.github.io/lokal-modeller/#sozluk)** · [Çevrimdışı tek dosya](ders-01.html) · [Serinin sözlüğü (Markdown)](SOZLUK.md)

Canlı site tarayıcıda doğrudan açılır. Çevrimdışı kullanmak istersen `ders-01.html` dosyasını indirip açabilirsin (kaynak bağlantıları için internet gerekir).

**Hesaplayıcı (`H`)** üzerinden kendi ekran kartının VRAM'ine göre model ağırlığı, KV cache ve token bütçesi hesabı yapabilirsin. **Sözlük (`S`)** üzerinden hem Ders 1'deki 50 kavramı (tıklayınca ilgili ekrana gider) hem de serinin 72 kavramını ara. **Metin (`M`)** düğmesi o ekrandaki anlatımı gösterir.

## Üç kısa deneme

1. [Bağlam penceresi](ders-01.html#16) için giriş miktarını değiştir. 8.192 tokenlık pencerede yanıt için ne kadar yer kaldı?
2. [Kuantizasyon](ders-01.html#19) ekranında 7B seç. 8 bitten 4 bite geçince hangi değer sabit kalıyor? Ham ağırlık hesabına başka ne eklemek gerekir?
3. [Qwen3 tablosunda](ders-01.html#49) IFEval ve ZebraLogic arasında geçiş yaparak 4B ve 8B sonuçlarını karşılaştır. İki test aynı modeli mi öne çıkarıyor? Senin işin için hangi hatayı ayrıca kontrol etmek gerekir?

## Kısayollar

Sağ ve sol oklar ekranı, yukarı ve aşağı oklar kavramı değiştirir. S sözlüğü, İ içindekileri, M o ekrandaki metni açar. Esc ile kapat. F tam ekranı, K sade kayıt görünümünü açıp kapatır. T kapakta karşılaştırma tablosunu gösterir. Başlangıca dönmek için Home tuşuna bas.


**Boşluk** kapakta tabloyu açar ve iki test arasında geçiş yapar. Ders içinde görseldeki seçimi değiştirir. Seçenek yoksa sonraki kavrama geçer. Alttaki küçük görsellere tıklayarak konular arasında gezinebilirsin.

- Model adında **1** ve **7** ile 1.5B ve 7B arasında geçiş yap.
- Bağlam hesabında **+** ve **−** ile girdi miktarını değiştir.
- Ham ağırlık hesabında **4**, **8** ve **1** ile 4, 8 ve 16 biti dene.
- [Bellek örneğinde](ders-01.html#25) **+** ve **−** ile ek alanı değiştir. 4 GB sınırını hangi noktada aşıyorsun? Bu hesap temsili.
