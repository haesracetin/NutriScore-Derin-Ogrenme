# Türkçe test seti (v3, 18.10.2026)

Türkiye'de satılan **162 paketli gıdanın** besin tablosu fotoğrafı + projenin formatında etiketler.
Esra 139 ürün (`tr-e000`…`tr-e139`), Tuğra 23 ürün (`tr-p01`…`tr-p23`). Telefon fotoğrafları; eğik, döndürülmüş, parlamalı, bulanık olanlar var.
`tr-e106` besin tablosu olmadığı için alınmadı (`haric_tutulanlar/`).

## Dosyalar
- `images/` değerlendirmede kullanılacak tek besin tablosu fotoğrafı · `on_yuz/` ön yüzler · `ek_fotograflar/` Tuğra'nın ek açıları
- `labels.json` kayıtlar (eğitim paketindeki `records` alanlarıyla aynı) · `etiketler.csv` tablo hâli (`;`) · `esra_etiket_duzeltmeleri.csv` Esra'nın etiketiyle farklar (56 ürün)

## Etiketleme
- Değerler 100 g/100 ml; kanonik anahtarlar (`energy_kj_100g`, `fat_100g`…). Enerji kJ/kcal, diğerleri g. "<0,5" → 0,5. Etikette olmayan alan yazılmadı.
- Etikette basılı değer esastır (fiziksel tutarsız olsa bile: `tr-e089`, `tr-e139`).
- Tüm 162 fotoğraf **iki tam turda** tek tek etiketle karşılaştırıldı (YZ destekli). 2. turda ek düzeltmeler: `tr-e009` kJ 2216→2316, `tr-e041` okunamayan lif kaldırıldı, `tr-e080` tuz 1,8→1,78, marka adı Kokca→Çokça, `tr-e026` bağlamı kesinleşti.
- `check_note`: etiket tuzakları (kayık değer sütunu, ters "kcal/kj" başlığı, "kg" birimi, bulanıklık).
- Hazırlanarak tüketilen ürünlerde (puding, hazır çorba, noodle, hazır kahve, çay, konsantre içecek) hazırlanmış sütun alındı (`basis`).

## Nutri-Score ve karar örnekleri
- Bağlam ürün türü + içindekilerden: içecek (süt/ayran/hazır kahve-çay dahil), peynir, yağ/kuruyemiş/tohum, kırmızı et, meyve-sebze %, tatlandırıcı.
- `ctx_ok=False` 15 ürün, `label_ok=False` 8 ürün. Harfi hesaplanamayan: tr-e085, tr-e111, tr-e114, tr-e137, tr-e138.
- **`decision=True` 140 ürün** harf doğruluğu için kullanılır: A 22, B 17, C 29, D 21, E 51. Alan doğruluğu tüm 162 üründe, yalnız `_100g` alanlarında ölçülür.

## Notlar
- `tr-p08` = `tr-e068` aynı ürün (`same_product_as`). Biscolata Mood ve Ozmo Hoppo değerleri aynı.
- Yalnızca test içindir; eğitim/ayar seçimi için kullanılmaz.
- Parçaları aynı klasöre çıkarın.

```python
import json
T = json.load(open("turkce_test_seti/labels.json"))["records"]
for r in T: r["image_path"] = "turkce_test_seti/" + r["image_file"]
```
