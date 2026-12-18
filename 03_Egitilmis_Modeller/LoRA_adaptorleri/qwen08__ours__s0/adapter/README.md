---
base_model: Qwen/Qwen3.5-0.8B
library_name: peft
pipeline_tag: image-text-to-text
tags:
- lora
- transformers
---

# qwen08__ours__s0

Besin tablosu görüntülerinden yapılandırılmış besin değerleri çıkarmak için eğitilmiş LoRA adaptörü.

- Taban model: `Qwen/Qwen3.5-0.8B`
- Yöntem: Eşik ağırlıklı ince ayar (TW)
- Tohum: 0
- LoRA r / alfa / dropout: 16 / 32 / 0.05
- Veri revizyonu: `7d3245ca596f0c8f41dc740ca0fa5987b1e0fd4d`
- Eğitim ortamı: NVIDIA A100-SXM4-80GB

Bu klasörde taban model değil, yalnızca adaptör vardır. Taban model ayrıca indirilmelidir. Eğitim ayarları ve süreleri bir üst klasördeki `run_meta.json`, eğitim kaybı `train_log.csv`, test tahminleri `preds_test.jsonl` dosyasında yer alır.
