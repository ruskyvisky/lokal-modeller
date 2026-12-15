# Donanım kayıtları

Henüz ölçüm yok. Bu tablo gönüllü örnekleri gösterir. İsim, günlük dosyası, kullanıcı yolu veya gerçek müşteri mesajı paylaşma.

| Tarih / sistem | CPU / RAM | GPU / VRAM | Ollama sürümü / işlemci dağılımı | Model / ID / quant | Context | İlk metin sn | tok/sn | Görev / hata |
|---|---|---|---|---|---|---|---|---|

`ollama --version`, `ollama list`, `ollama show MODEL` ve çalışırken `ollama ps` kullan. İlk yüklemeyi ayırmak için `ollama stop MODEL` sonrası bir kez ölç, sonra durdurmadan aynı komutu üç kez çalıştır. İlk sonucu ayrı yaz, sonraki üç değerin her sütunda ortancasını al. Tekrarlanan girdide önbellek etkisi olabilir. İlk metin süresi istemcinin gördüğü ilk boş olmayan içerik parçasına kadardır. tok/sn yalnız üretim süresini kullanır. Farklı tokenizer'larda saniyede aynı sayıda token aynı miktarda Türkçe metin demek değildir.
