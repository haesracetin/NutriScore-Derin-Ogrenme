# Eğitilmiş modeller

- `NutriCNN/nutricnn_harf_tohum0.pt`: 45 numaralı notebook'ta tanımlanan NutriCNN'nin beş sınıflı harf tahmini için tohum 0 ağırlığı.
- `LoRA_adaptorleri/`: Qwen3.5-2B (1 standart SFT koşusu) ve Qwen3.5-0.8B (3 SFT + 3 eşik ağırlıklı koşu) adaptörleri. Her koşuda adaptör yapılandırması, ağırlıkları, eğitim günlüğü, tahminler ve koşu ayarları vardır.

LoRA adaptörlerini kullanmak için ilgili taban model ve mevcut koşunun kullandığı PEFT/Transformers sürümü gerekir. Ağırlıklar tüm makale koşularını kapsamaz. Yön modeli ağırlığı (`orient_best.pt`) ve diğer mimarilerin ağırlıkları bu arşivde bulunmaz; ilgili eğitim notebook'ları yeniden üretmek için kullanılabilir.

> **GitHub notu:** `adapter_model.safetensors` (7 adet, 42–66 MB) ve `NutriCNN/nutricnn_harf_tohum0.pt` (7 MB) dosyaları boyut sınırı nedeniyle bu depoya yüklenmemiştir; klasörlerde yapılandırma, günlük ve tahmin dosyaları bulunur.
