# Lokal model sözlüğü

[Ders 1 için 50 kavram](ders-01.html) · [Kullanım](BASLA.md) · [Ders 2 sayfası](ders-02.html) · İlk 72 madde uygulama dosyalarına göre, sonrakiler Ders 2’ye göre sıralı.

## [Uygulama 1](01.md)

**01 · Lokal model** — Yanıtı kendi cihazında üreten model. İndirme için ağ gerekebilir.

**02 · Bulut modeli** — Hesap uzak sunucuda yapılır. Aynı uygulama iki türü de sunabilir.

**03 · LLM** — Metni token dizisi olarak işleyen büyük dil modeli.

**04 · Ollama** — Modeli indiren, çalıştıran ve uygulamalara sunan yazılım.

**05 · Ağırlık** — Eğitim sırasında öğrenilen sayısal değer.

**06 · Inference** — Eğitilmiş modeli yeni bir girdide çalıştırma.

**07 · Prompt** — Modele verilen istek ve beraberindeki bilgi.

**08 · Token** — Metnin işlendiği birim. Bir Türkçe kelime birkaç parçaya ayrılabilir.

**09 · Tokenizer** — Metni modelin token kimliklerine dönüştüren araç.

**10 · Context** — Bir yanıt için modele sunulan içerik. Önceki mesajlar da yer kaplar.

## [Uygulama 2](02.md)

**11 · Parametre / B** — Öğrenilen değerlerden biri. 3B yaklaşık üç milyar parametre demek.

**12 · Base** — Temel eğitimi tamamlanmış model. Sohbet talimatlarına özel uyarlama görmemiş olabilir.

**13 · Instruct** — Talimat izlemeye uyarlanmış model.

**14 · Model kartı** — Kullanım, dil, sınırlar ve lisans gibi bilgilerin yer aldığı açıklama.

**15 · Açık ağırlık** — Ağırlıkları edinip çalıştırabilirsin. Lisans koşullarını ayrıca oku.

**16 · Açık kaynak** — Kaynağın incelenmesi, değiştirilmesi ve paylaşılmasıyla ilgili özgürlükler içerir. Ağırlık erişimi tek başına yeterli ölçüt olmaz.

**17 · Hugging Face Hub** — Model dosyalarının ve kartlarının paylaşıldığı platform.

**18 · GGUF** — Ağırlıkları ve model bilgilerini saklayan dosya biçimi.

**19 · Quantization** — Sayıları daha az hassas biçimde saklayarak bellek ihtiyacını düşürme. Kalite değişebilir.

**20 · Q4 / Q8** — Yaklaşık 4 ve 8 bitlik temsil aileleri. Her katman aynı bit sayısını kullanmayabilir.

**21 · CPU** — Genel amaçlı işlemci. Modeli sistem belleğiyle çalıştırabilir.

**22 · GPU** — Çok sayıda paralel hesabı üstlenebilen işlemci.

**23 · RAM** — Çalışan programların kullandığı sistem belleği.

**24 · VRAM** — Ayrık ekran kartının kendi belleği.

**25 · Birleşik bellek** — CPU ve GPU'nun aynı bellek havuzunu paylaştığı mimari.

**26 · Offload** — Bazı hesapların veya model katmanlarının başka işlemciye aktarılması.

**27 · Context window** — Tek seferde ele alınabilen token sınırı. Cevap için de pay bırak.

**28 · KV cache** — Önceki tokenların bazı ara hesaplarını saklar. Uzun konuşmada bellek maliyeti artabilir.

**29 · MoE** — Her token için uzman alt ağların bir kısmını etkinleştiren mimari. Toplam ve aktif parametre sayıları farklıdır.

**30 · Etiket / tag** — Modelin seçilen varyantını belirtir. Aynı etiket güncellenebileceği için ID de kaydet.

## [Uygulama 3](03.md)

**31 · Halüsinasyon** — Örneğin defteri görmeden boş yer olduğunu söylemek gibi dayanaksız üretim.

**32 · System prompt** — Uygulamanın modele verdiği genel davranış talimatı.

**33 · Temperature** — Örneklemede seçimlerin dağılımını etkiler. Düşük değer doğruluk garantisi vermez.

**34 · Chunk** — Arama için ayrılmış metin parçası. Burada tek tarife satırı.

**35 · Embedding** — Metni anlam benzerliği gibi ilişkileri yansıtan bir sayı dizisiyle temsil etme.

**36 · Kosinüs benzerliği** — İki vektörün yön yakınlığı. Belgenin güncelliğini ölçmez.

**37 · Vektör dizini** — Benzer vektörleri aramayı kolaylaştıran veri yapısı.

**38 · Retrieval** — Soruya yanıt verebilecek parçaları bulma.

**39 · RAG** — Bulunan parçaları modele vererek cevap üretme.

**40 · Fine-tuning** — Ek örneklerle model parametrelerini uyarlama.

**41 · LoRA** — Büyük ağırlıkların çoğunu sabit tutup küçük ek matrisleri eğitme yöntemi.

**42 · Atıf** — Bir iddianın dayandığı satıra işaret. Satırı açıp doğrula.

## [Uygulama 4](04.md)

**43 · API** — Programların konuşma kuralları. Örnekte sohbet isteği gönderiyoruz.

**44 · Localhost** — Kendi bilgisayarını gösteren ağ adı. Arkadaki servis dışarı bağlanabilir.

**45 · JSON** — Alan ve değerlerle veri aktarmaya yarayan metin biçimi.

**46 · Şema** — Hangi alanların hangi türde olacağını tarif eder.

**47 · Tool calling** — Model bir araç ve girdiler önerir. Uygulama kontrol eder ve çalıştırabilir.

**48 · Argüman** — Fonksiyona verilen değer. Örneğin kişi sayısı 6.

**49 · İş akışı** — Uygulamanın önceden belirlediği işlem sırası.

**50 · Ajan** — Hedef için sonraki adımı seçip sonuçlara göre devam edebilen sistem.

## [Uygulama 5](05.md)

**51 · TTFT** — İlk tokena kadar geçen süre. Örnekte kullanıcıya görünen ilk metin parçasını ölçüyoruz.

**52 · tok/sn** — Üretilen token sayısının üretim süresine bölümü.

**53 · Soğuk başlangıç** — Modelin belleğe yüklenmesini de içeren ilk çalışma.

**54 · Sıcak çalışma** — Model bellekteyken yapılan istek.

**55 · Benchmark** — Koşulları ve puanlaması tanımlı karşılaştırma testi.

**56 · Regresyon** — Önceden geçen bir görevin değişiklikten sonra bozulması.

## [Uygulama 1 ek sözlüğü · Model nerede çalışır?](ilk-model/README.md)

**57 · Self-hosting** — Modelin çalıştığı yazılımı sen işletirsin. Makineyi kiralayabilirsin.

**58 · Yönetilen API** — Hazır bir modele istek gönderirsin. Sunum altyapısını sağlayıcı işletir.

**59 · Notebook** — Açıklama, kod ve sonuçları hücreler hâlinde bir arada tutan defter.

**60 · Runtime** — Kodu o an çalıştıran ortam. Defter dosyasından ayrı bir ömrü olabilir.

**61 · Kernel** — Defterdeki komutları işleyen ve değişkenleri bellekte tutan süreç.

**62 · Accelerator** — Belirli hesapları hızlandıran GPU veya TPU gibi donanım.

**63 · CUDA** — NVIDIA GPU üzerinde hesap çalıştırmaya yarayan platform. Örnek defter bunu kullanır.

**64 · Kota** — Hesaba tanınan kullanım sınırı. Kaynağın her an hazır olacağını göstermez.

**65 · Pod** — Bu derste Runpod üzerinden ayırdığın hesaplama ortamı.

**66 · Image** — Çalışma ortamını oluşturan yazılım ve bağımlılıkların başlangıç kalıbı.

**67 · Container** — Image üzerinden başlatılmış, yalıtılmış çalışma ortamı.

**68 · Volume** — Dosya tutmak için bağlanan depolama alanı. Ömrü türüne göre değişir.

**69 · Serverless** — Sunucuları sağlayıcı yönetir. Sen çağrılacak işi ve ihtiyaçlarını tanımlarsın.

**70 · Scale to zero** — İş yokken çalışan örnek sayısının sıfıra inebilmesi. Diğer kaynaklar ücretli kalabilir.

**71 · Endpoint** — Bir uygulamanın istek kabul ettiği adres. Yerel de uzak da olabilir.

**72 · Model revizyonu** — Aynı adla yayımlanmış model dosyalarının belirli bir sürümü.

## [Ders 2](ders-02.html)

**73 · Inference engine** — Çıkarım motoru. Model dosyasını açıp hesabı yapan yazılım. Ollama'nın altındaki llama.cpp gibi.

**74 · Chat template** — Sohbet şablonu. Mesajın başına ve sonuna konuşanı belirten işaretleri koyan kalıp.

**75 · Sampling** — Örnekleme. Olasılık listesinden sıradaki token'ı seçme işi.

**76 · Grounding** — Kaynağa dayandırma. Cevabı modelin aklına değil, önüne konan metne dayandırma.

**77 · Prefill** — Okuma aşaması. Gönderilen metnin bütün tokenlarının ilk cevaptan önce işlenmesi.

**78 · Decode** — Yazma aşaması. Cevabın token token üretilmesi.

**79 · Memory bandwidth** — Bellek bant genişliği. Belleğin saniyede taşıyabildiği veri.

**80 · Layer** — Katman. Her token'ın sırayla geçtiği hesap basamaklarından biri.

**81 · Attention** — Dikkat. Bir token'ın önceki tokenlardan hangisine ne kadar bakacağını tartan mekanizma.

**82 · Key / Value** — Anahtar / Değer. Her token için tutulan iki kayıt: neyle eşleşeceği ve taşıdığı bilgi.

**83 · Prompt caching** — İstem önbelleği. Başı değişmeyen metnin KV cache'ini tekrar kullanma.

**84 · Reasoning model** — Düşünen model. Cevaptan önce ara adımlarını yazmaya alıştırılmış model.

**85 · Thinking token** — Düşünme token'ı. Modelin cevaptan önce kendine yazdığı notların tokenları. Context'ten yer kaplar.

**86 · Multimodal** — Çok kipli. Metnin yanında resim gibi başka girdileri de işleyebilen model.

**87 · Logprobs** — Log olasılıkları. API'nin aday tokenların olasılıklarını logaritma olarak döndüren seçeneği.
