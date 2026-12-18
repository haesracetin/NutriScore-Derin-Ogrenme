# Kodlar (Jupyter Notebook)

Dosya adlarındaki numaralar deney aşamalarını gösterir; ancak her notebook bağımsız çalışmaz. Notebook'ların çoğu Colab/A100 için hazırlanmıştır. GPU gerektirmeyenler CPU'da çalışır.

## Çalıştırma düzeni

1. 00 ile OFF hazırlık paketi oluşturulur; etiket doğrulaması ile v2/v3 sürümleri hazırlanır. 32 ve 33 isteğe bağlı veri paylaşım/yükleme adımlarıdır.
2. `2_Gorsel_Dil_Modelleri_Egitim/Ilk_Kosular/` altında 01–16 numaralı ilk eğitim ve referans koşuları bulunur. 17 sonuçları özetler, 18 hedefli doğrulama listesini üretir.
3. 19/20 ile zor koşul testleri, 29/30 ile ek eğitimler, 31 ile VLM açıklanabilirlik analizi yapılır. 34 Türkçe v4 verilerini değerlendirir; 35/36 OFF etiket kontrolü ve yeniden puanlama içindir.
4. 37 ve 41–44 ek karşılaştırma, öğrenme eğrisi, damıtma ve Türkçe v5 deneylerini içerir.
5. 45 ve 46 dört mimariyi eğitir; 47/48 yön düzeltmesini test eder, 49 Grad-CAM analizini üretir.

Colab notebook'ları Drive'daki `prep_bundle_v2.zip`, `prep_bundle_v3.zip`, `upload_Derin_odev.zip`, `turkce_test_seti_v4_parca*.zip`, `turkce_test_seti_v5_parca*.zip` ve `nutriscore_project/` gibi girdileri kullanır. Bunların tam sürümleri teslim arşivinde yer almaz. İlgili sürümler temin edildikten sonra notebook'un başındaki girdi koşulları ve Drive yolları kontrol edilmelidir. 47/48 özellikle 46'nın ürettiği yön ağırlığına ve VLM adaptörlerine ihtiyaç duyar.

43 numaralı Batch API notebook'u ücretli bir dış hizmet kullanır; mevcut sonuçları okumak için çalıştırılması gerekmez.

## 1_Veri_Hazirlama
| Notebook | Ne yapar |
|---|---|
| `00_hazirlik` | OFF veri setini indirir, BIO etiketlerini JSON'a çevirir, Nutri-Score 2023 hesaplayıcısını doğrular ve hazırlık paketini üretir (GPU gerekmez) |
| `nutriscore_veri_seti` | İlk veri seti hazırlığı |
| `32_veri_setini_paketle` / `33_veri_setini_kullan` | İnce ayar veri setini paketler ve kullanır |
| `35_test_fotolarini_disa_aktar` | Test fotoğraflarını dışa aktarır |

## 2_Gorsel_Dil_Modelleri_Egitim
| Notebook | Ne yapar |
|---|---|
| `nutriscore_experiments` | İlk model deneyleri |
| `29_qwen08_hepsi_tek_seferde` | Qwen3.5-0.8B ile tüm koşular |
| `30_h1_iyilestirilmis_tek_seferde` | Eşik-bilinçli eğitim (H1, ön kayıtlı) |
| `41_final_A` | Türkçe set ve veri artırmalı ince ayar (H6) |
| `42_final_B` | Öğrenme eğrisi, etiket gürültüsü, ek tohumlar, tüm tahminlerin dışa aktarımı |
| `43_buyuk_model_batch` | Büyük bulut modeli referansı (Batch API) |
| `44_damitma` | Büyük modelden küçük modele damıtma (H7) |

## 3_Degerlendirme_ve_Istatistik
| Notebook | Ne yapar |
|---|---|
| `17_sonuclar` | Sonuç tabloları ve istatistik testleri (GPU gerekmez) |
| `18_hedefli_dogrulama` | Hedefli test etiketi doğrulaması (GPU gerekmez) |
| `19_zor_kosullar_qwen` / `20_zor_kosullar_gemma` | Düşük çözünürlük gibi zor koşullarda test |
| `34_turkce_test` | Türkçe test seti (H3) |
| `36_v3_yeniden_puanla` | Düzeltilmiş etiketlerle (v3) yeniden puanlama |
| `37_tabloyu_tamamla` | Eksik tablo hücrelerini tamamlar |

## 4_Dort_Mimari_CNN_ViT (ödevin istediği 4 mimari)
| Notebook | Ne yapar |
|---|---|
| `45_cnn_harf_tabani` | NutriCNN (bizim CNN'imiz, sıfırdan), ResNet-50, EfficientNetV2-S ve ViT-B/16 ile fotoğraftan doğrudan harf tahmini (3 tohum) |
| `46_yon_tespiti` | Aynı 4 mimariyle fotoğraf yönünün (0/90/180/270°) tespiti |
| `47_rotasyon_ve_foto_kalitesi` | Yön düzeltmesinin VLM'lere etkisi ve fotoğraf kalitesi analizi |
| `48_rotasyon_tam_analiz` | Sentetik döndürme senaryolarının tam analizi |

## 5_Aciklanabilir_YZ
| Notebook | Ne yapar |
|---|---|
| `49_cnn_xai` | 4 mimari × 2 görev için Grad-CAM, zenginleşme ve silme testleri |
| `31_xai` | Görsel-dil modelleri için örtme (occlusion) analizi ve risk skoru |

Kayıtlı sonuçların bir kısmı ayrı CSV/JSONL/NPZ dosyalarındadır; notebook'ların tamamında çalıştırma çıktısı gömülü değildir.

`sonuclari_kontrol_et.py` kayıtlı yön tahminlerinden doğrulukları tekrar hesaplar ve NPZ dosyalarının boyutlarını/olasılıklarını kontrol eder. Bu kontrol yeniden eğitim veya harf etiketlerinin tam doğrulaması değildir.
