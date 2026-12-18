# Nutri-Score: Derin Öğrenme Dersi Projesi

**Sakarya Üniversitesi – Bilgisayar Mühendisliği Bölümü**

Tuğra Yavuz · Esra Çetin · Sümeyye Karataş · Sude Kocaacar · Ahmet Bektaş


> **Not:** Teslim e-postasındaki zip yalnızca makaleyi (PDF + LaTeX) içerir; kodlar, sonuçlar ve etiketler bu depodadır. LoRA adaptörlerinin (`adapter_model.safetensors`) ve NutriCNN ağırlığının (`.pt`) boyutu GitHub web yükleme sınırını aştığı için depoda yalnızca yapılandırma, eğitim günlüğü ve tahmin dosyaları vardır. `04_Etiketler/off_hazirlik_paketi/off_cache.json` boyut nedeniyle `off_cache.json.gz` olarak sıkıştırılmıştır (`gunzip` ile açılır).

## Proje amacı

Paketli gıdaların besin tablosu fotoğraflarından Nutri-Score (A–E) tahmini yapılması; dört görüntü sınıflandırma mimarisinin doğrudan harf ve fotoğraf yönü tespiti görevlerinde karşılaştırılması; görsel-dil modeli ile tablo okuma yönteminin değerlendirilmesi.

## Teslim içeriği

| Klasör | İçerik |
|---|---|
| [01_Kodlar](01_Kodlar/README.md) | Jupyter notebook'ları, veri hazırlama, eğitim, değerlendirme ve açıklanabilirlik |
| [02_Sonuclar](02_Sonuclar/README.md) | Tahminler, metrikler, eğitim geçmişleri ve grafikler |
| [03_Egitilmis_Modeller](03_Egitilmis_Modeller/README.md) | 7 LoRA adaptörü ve NutriCNN harf sınıflandırıcısının ağırlığı |
| [04_Etiketler](04_Etiketler/README.md) | Etiket dosyaları, veri hazırlama çıktıları ve doğrulama kayıtları |
| 05_Makale | İngilizce makale ve LaTeX kaynakları (teslim zip'inde, hocaya ayrıca gönderilmiştir) |

## Dört mimari: ödevin ana deneyleri

| Mimari | Parametre (milyon) | OFF harf doğruluğu (%) | Türkçe harf doğruluğu (%) | OFF yön doğruluğu (%) | Türkçe yön doğruluğu (%) |
|---|---:|---:|---:|---:|---:|
| NutriCNN (sıfırdan) | 1,88 | 29,0 | 25,3 | 88,3 | 84,2 |
| ResNet-50 | 23,52 | 35,4 | 35,0 | 77,8 | 69,4 |
| EfficientNetV2-S | 20,18 | 29,0 | 24,0 | 84,2 | 84,3 |
| ViT-B/16 | 85,80 | 33,8 | 30,1 | 84,7 | 84,4 |

Harf tahmini 3 tohumun ortalamasıdır (OFF: 130; Türkçe v5: 576 karar örneği). Yön tahmini yapay döndürülmüş görüntülerde, OFF ve Türkçe verisiyle eğitilmiş modellerin test sonuçlarıdır (tek tohum; OFF: 796; Türkçe: 880 döndürülmüş örnek). Harf tahmininde çoğunluk sınıfı referansı OFF'ta %27,7, Türkçe sette %36,5'tir. Holm düzeltmesinden sonra hiçbir mimari bu referansı anlamlı ölçüde aşmamıştır.

- Harf: [45_cnn_harf_tabani.ipynb](01_Kodlar/4_Dort_Mimari_CNN_ViT/45_cnn_harf_tabani.ipynb) · [sonuç tablosu](02_Sonuclar/cnn_harf_sonuc/cnn_harf_sonuclar.csv)
- Yön: [46_yon_tespiti.ipynb](01_Kodlar/4_Dort_Mimari_CNN_ViT/46_yon_tespiti.ipynb) · [sonuç tablosu](02_Sonuclar/cnn_yon_sonuc/cnn_yon_sonuclar.csv)
- Açıklanabilirlik: [49_cnn_xai.ipynb](01_Kodlar/5_Aciklanabilir_YZ/49_cnn_xai.ipynb) · [Grad-CAM sonuçları](02_Sonuclar/cnn_xai_sonuc/cnn_xai_sonuclar.csv)

## Veri kaynakları ve çalıştırma

- Open Food Facts: [nutrient-detection-layout](https://huggingface.co/datasets/openfoodfacts/nutrient-detection-layout), sabit revizyon: `7d3245ca596f0c8f41dc740ca0fa5987b1e0fd4d`.
- Türkçe fotoğraf koleksiyonu: [Google Drive klasörü](https://drive.google.com/drive/folders/1GEjAGNgtNjqwpt36-OrjqGoUQ0bgkGzF?usp=sharing). Erişim ve sürüm kontrolü gerekir.

Makaledeki son deneyler OFF v3 (199 test ürünü) ve Türkçe v5 (703 ürün) ile raporlanmıştır. Teslim arşivi bütün ham fotoğrafları içermez; doğrulama için ayrılmış bazı OFF görüntüleri, OFF v1 hazırlık verisi ve Türkçe v3 etiketi (162 ürün) mevcuttur. Nihai deneylerin yeniden üretilmesi için OFF v2/v3 paketleri, Türkçe v4/v5 arşivleri ve eksik koşu adaptörleri ayrıca gereklidir. Bu girdiler olmadan kaydedilmiş sonuç tabloları ve grafikler incelenebilir, ancak bütün eğitimler tekrar edilemez.

Notebook'lar Google Colab ortamında hazırlanmıştır. GPU deneyleri A100 ile, istatistik ve veri hazırlama notebook'ları CPU ile çalıştırılabilir. Çalıştırma sırası ve girdiler için [kod kılavuzuna](01_Kodlar/README.md) bakınız.

Kayıtlı yön sonuçlarını eğitim veya internet bağlantısı olmadan kontrol etmek için, NumPy kurulu bir Python ortamında arşiv kökünden:

```bash
python 01_Kodlar/sonuclari_kontrol_et.py
```
