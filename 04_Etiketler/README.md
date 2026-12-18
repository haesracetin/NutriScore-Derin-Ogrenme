# Veri ve etiket kayıtları

| Klasör / dosya | Açıklama |
|---|---|
| `off_hazirlik_paketi/bundle.json` | OFF hazırlık paketi v1; 2.595 eğitim, 288 doğrulama, 199 test kayıt. `test_verified=false`. |
| `off_hazirlik_paketi/calculator_validation.csv` | Hesaplayıcı doğrulama tablosu. |
| `off_hazirlik_paketi/off_cache.json` | OFF bağlam önbelleği. |
| `ham_foto_setleri_etiketleri/` | İlk fotoğraf kümelerinin etiket kayıtları. |
| `turkce_set/labels.json` | Türkçe v3; 162 kayıt, 140 harf değerlendirme örneği. |
| `turkce_set/etiket_duzeltme_onerileri.csv` | OFF hedefli doğrulamada 33 yapay zekâ destekli düzeltme önerisi ve inceleme sütunları (önceki adı `verified_ai_onerisi.csv`). |
| `turkce_set/kor_dogrulama_eslesmesi.json` | Kör kontrol için oluşturulmuş görsel–ürün kimliği eşleştirmesi (ChatGPT destekli doğrulama iş akışına ait dosya). |
| `turkce_set/test_etiket_duzeltmeleri_v3.csv` | OFF v3 düzeltme farkları; tek başına tam v3 hazırlık paketi değildir. |

Türkçe v3 etiketleme ayrıntıları için `turkce_set/README_etiketleme_kurallari.md` dosyasına bakınız. Nihai v4/v5 Türkçe verileri ve OFF v2/v3 tam paketleri bu arşivde olmadığından eski etiket sürümleri nihai deneylerin girdisi olarak kullanılmamalıdır.
