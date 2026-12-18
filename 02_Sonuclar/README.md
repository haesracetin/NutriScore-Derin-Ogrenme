# Sonuçlar (her klasör = bir notebook'un çıktısı)
Tahminler `.jsonl` (satır = ürün), özetler `.csv`, grafikler `.png`. Dosya adı kalıbı: `<model>__<yöntem>__s<tohum>`; `tr__` öneki Türkçe test seti, yoksa OFF (Open Food Facts) testi.
Yöntem: zeroshot = ince ayarsız, sft = standart ince ayar, ours = ön kayıtlı eşik-bilinçli eğitim, fixed/lowres = zor koşul.

| Klasör | Üreten | İçerik |
|--------|--------|--------|
| qwen__zeroshot__s0, qwen08__zeroshot__s0 | erken koşular | Sıfır-atış tahminleri |
| results, results_1, results_2 | 17 | Özet/istatistik tabloları (summary_mean_std, paired_tests, subsets, error_breakdown, run_cost, train_curves). Üç ayrı tarihsel aşama; sonuncusu en güncel. Nihai v3 için v3_sonuc ve makale tablolarını kullanın |
| hedefli_dogrulama | 18 | Elle doğrulanacak alanlar (`to_verify.csv`, `OKU_BENI.txt`, `images/`) |
| stress__qwen, stress__qwen08, stress__gemma | 19/20/29 | Zor koşul (düşük çözünürlük) koşuları |
| xai_sonuc_1 | 31 | VLM açıklanabilirlik: harf açıklamaları, güven, hedefli/grid analizleri |
| turkce_sonuc | 34 | Türkçe test seti tahminleri + `sonuc_ozet.csv` |
| v3_sonuc | 36 | Düzeltilmiş etiketlerle yeniden puanlama (hipotez testleri v2/v3) |
| tamamla_sonuc | 37 | Tabloyu tamamlayan koşular (LayoutLM, os2 vb.) |
| final_a_sonuc | 41 | Veri artırma, tuzak/hata türleri, temiz test |
| final_b_sonuc | 42 | Öğrenme eğrisi, gürültü, LayoutLM, Gemma, ek tohumlar |
| sonuc_buyuk_model | 43 | Büyük model (referans) tahminleri, `predictions_parca_1..5` |
| damitma_sonuc | 44 | Damıtma koşuları + ön kayıt |
| cnn_harf_sonuc | 45 | Harf tabanı: 4 mimari, karışıklık matrisi; ağırlık 03_Egitilmis_Modeller/NutriCNN klasöründe |
| cnn_yon_sonuc | 46 | Yön tespiti sonuçları, doğal Türkçe fotoğraflar |
| rotasyon_sonuc | 47 | Yön düzeltmesi + fotoğraf kalitesi (AUROC) |
| rotasyon_tam_sonuc | 48 | Tam döndürme analizi (net rotasyon 0–3, eşik tau) |
| cnn_xai_sonuc | 49 | CNN Grad-CAM, silme eğrileri, özet |
