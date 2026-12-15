# İlk modelimi nerede çalıştırayım?

Bölüm 2, 4, 5 ve 8 • [Yerel başlangıç](../01.md) · [Sözlük](../SOZLUK.md) · [Ölçüm fişi](kayit.csv)

**Tek yol seç.** PC'de ağ kapalıyken denemek için Ollama, kurulumsuz bir ders için Colab, Kaggle'daki veriyle denemek için Kaggle, ortamı kendin seçmek için Runpod Pod, aralıklı çalışan Python işini uzaktan çağırmak için Modal Functions. Bunlar seçili ürünlerin kullanım örnekleri. Aynı sağlayıcı başka yöntemler sunabilir.

Hazırlık sürümü. Canlı GPU doğrulaması yapılmadı. Yalnız kurgusal mesajı kullan. Hesap, kota, internet, ücret ve erişim koşullarını başlamadan incele. Kişisel veri, oturum bağlantısı, ödeme ekranı, API anahtarı ve özel belge paylaşma. Modeli indirmen [lisans](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) koşullarını kaldırmaz.

## Bilgisayarında

[İlk uygulama](../01.md) adımlarını izle. Terminal yolunda indirme için `ollama pull qwen2.5:1.5b`, ağ kapalıyken sohbet için `ollama run qwen2.5:1.5b`. Sohbet açıkken ikinci terminalde `ollama ps`, ardından `ollama show qwen2.5:1.5b`. Bitince `/bye`, modeli bellekten indirmek için `ollama stop qwen2.5:1.5b`. Diskteki kopya kalır. Özel GPU olmadan CPU yolunu deneyebilirsin. [İşlemci desteği](https://docs.ollama.com/gpu).

## Tek defter, üç farklı makine

[ilk-model.ipynb](ilk-model.ipynb) dosyasını indir. GitHub'da dosya sayfasındaki ham dosya indirme düğmesini kullanabilir veya ZIP'i açabilirsin. Aşağıdaki üç yoldan yalnız birini izle. Dosyayı içe aktarmak hücreleri çalıştırmaz. GPU seçimini ve ağ erişimini doğrula. İlk kod hücresi GPU kontrolü, ikincisi paket hazırlığı, üçüncüsü iş tanımı, sonuncusu model çağrısı. PyTorch ve CUDA hazır olmalı. TPU bu örneğe uygun değil.

### Google Colab

1. [Colab](https://colab.research.google.com/) → File → Upload notebook. Google'ın barındırdığı çalışma zamanını kullan.
2. Runtime → Change runtime type → sunulan NVIDIA GPU. Ücretsiz erişim veya belirli kart garanti edilmez. Ücretli kaynağa kendiliğinden geçme.
3. Hücreleri yukarıdan aşağı tek tek çalıştır. GPU görünmüyorsa dur. Drive bağlamak gerekmiyor. Yanıtın ve GPU adının bir kopyasını al.
4. Runtime → Disconnect and delete runtime. Oturumları kontrol et. Kayıtlı defterin içindeki metin ve çıktılar ayrıca kalabilir. [Kaynak sınırları ve paylaşım](https://research.google.com/colaboratory/faq.html).

### Kaggle

1. [Code](https://www.kaggle.com/code) → New Notebook → File menüsünden defteri içeri al. Görünürlüğü özel tut. Hesabın ek doğrulama isterse yalnız resmî arayüzü kullan.
2. Notebook ayarlarında Accelerator için sunulan NVIDIA GPU'yu seç. Internet ayarını model ve paket indirmesi için kontrol et. Etkinleştiremiyorsan bu defterin çevrimiçi sürümü ilerlemez. Kota ve izinleri zorlamadan diğer yolu seç.
3. İlk GPU adını kaydet. İki GPU görünse bile örnek yalnız ilkini kullanır. Yanıtı al. Defteri kaydederken tüm hücreleri yeniden çalıştıran seçeneğin yeni iş başlatabileceğine dikkat et.
4. Aktif oturumu durdur ve arka planda iş kalmadığını kontrol et. [Kota](https://www.kaggle.com/docs/efficient-gpu-usage) · [GPU ve internet seçenekleri](https://github.com/Kaggle/kaggle-cli/blob/main/docs/kernels_metadata.md).

### Runpod Pods

1. [Pod yönetimi](https://docs.runpod.io/pods/manage-pods) ve [fiyat](https://docs.runpod.io/pods/pricing) sayfasını oku. Ücretlidir. Başlamadan hesap bakiyeni, GPU saat fiyatını, diskleri ve ne zaman kapatacağını yaz. GPU tahmini = saat fiyatı × toplam açık dakika / 60. Kurulum ve bekleme dahil. Disk ayrıca.
2. Pods → Deploy ile tek NVIDIA GPU ve JupyterLab sunan resmî PyTorch şablonunu seç. İlk denemede ayrı network volume gerekmez. Ücret özetini kontrol et. Hazır olduğunda Connect içindeki JupyterLab bağlantısını kullan. Bağlantıyı paylaşma.
3. Defteri yükle ve hücreleri çalıştır. Saklamak istediğin çıktıyı bilgisayarına indir, dosyayı açarak doğrula.
4. Stop GPU'yu bırakır, container diski silinebilir ve volume disk ücreti sürebilir. Terminate Pod'a bağlı veriyi kaybettirir. Sadece bu deneme için oluşturduğun, yedeğini doğruladığın kaynağı artık gerekmiyorsa sonlandır. Bağımsız network volume ayrıca kalabilir. [Depolama tablosunu](https://docs.runpod.io/pods/storage/types), Pods, Storage ve Billing ekranlarını kontrol et.

## Modal Functions

[modal_ornek.py](modal_ornek.py) aynı Python işini tek seferlik uzak fonksiyon olarak çalıştırır. [Kurulum](https://modal.com/docs/guide) ve [ücreti](https://modal.com/pricing) önce incele. Dosyanın olduğu klasörde, ayrı Python ortamında çalış. Windows PowerShell örneği için Python 3.11 gerekir.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install modal
.\.venv\Scripts\python.exe -m modal setup
.\.venv\Scripts\python.exe -m modal run modal_ornek.py
```

Mac/Linux'ta ilk komutta python3.11, diğerlerinde .venv/bin/python kullan. Kimlik doğrulama yerel kullanıcı ayarına yazılabilir. Anahtarları repoya koyma. Kod ve örnek girdi uzaktaki ortama gider. T4 talep edilir, gerçek kartı çıktıdan oku. Tek eşzamanlı container ve 600 saniye fonksiyon sınırı toplam harcama tavanı sağlamaz. Bu örnek kalıcı servis açmaz. Modeli yeniden indirebilir. İlk kurulum ve model yükleme gecikmesi oluşabilir. İş bitince Apps ve Usage üzerinde etkin kaynak ve tüketimi kontrol et. [Ölçekleme](https://modal.com/docs/guide/scale) · [Geçici ve kalıcı uygulamalar](https://modal.com/docs/guide/apps).

## Neyi karşılaştırabilirsin?

- Aynı Türkçe istekte iki sayı korundu mu, eksik tarife ve doluluk fark edildi mi? Model yanıtını kendi gözünle kontrol et.
- Ollama etiketi ile [Transformers sürümü](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) aynı aile ve boyutta. Hassasiyet, şablon, sistem mesajı, üretim ayarları ve motor değişebilir. Bu beş yolu tek donanım hız sıralamasına dönüştürme.
- GPU görünmüyorsa önce oturum türüne, paket bulunmuyorsa bağlantı ve çalışma ortamına, bellek hatasında çalışan diğer işlere bak. Ücretli oturumu açık bırakıp hata araştırma. Sorunu kaydet, kaynağı kapat, sonra incele.
- [Kayıt fişine](kayit.csv) sürelerin birimini yaz. Faturası oluşmamış maliyeti bilinmiyor diye işaretle. Ücretlerin görünmesi gecikebilir. İki modeli karşılaştırmak için [model seçimine](../02.md) bak.
