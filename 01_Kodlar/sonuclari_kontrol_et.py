"""Kaydedilmiş CNN tahminleri ve yön doğruluğu için çevrimdışı kontrol."""
from pathlib import Path
import csv
import numpy as np

BASE = Path(__file__).resolve().parents[1] / "02_Sonuclar"


def probabilities(path, expected):
    with np.load(path, allow_pickle=False) as data:
        if set(data.files) != set(expected):
            raise ValueError(f"{path.name}: beklenmeyen dizi alanları")
        arrays = {key: data[key] for key in expected}
    for key, arr in arrays.items():
        if arr.shape != expected[key]:
            raise ValueError(f"{path.name}/{key}: beklenmeyen boyut {arr.shape}")
        if not np.isfinite(arr).all() or np.any(arr < 0) or not np.allclose(arr.sum(1), 1, atol=1e-5):
            raise ValueError(f"{path.name}/{key}: geçersiz olasılık")
    return arrays


def rotation_accuracy(p):
    # 46_yon_tespiti.ipynb / rot4: [0 derece grubu, 90, 180, 270].
    y = np.repeat(np.arange(4), len(p) // 4)
    return round(100 * float((p.argmax(1) == y).mean()), 1)


def main():
    grade = BASE / "cnn_harf_sonuc"
    orient = BASE / "cnn_yon_sonuc"
    with (orient / "cnn_yon_sonuclar.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    print("Yön tespiti: kayıtlı tahminlerden tekrar hesaplanan doğruluklar")
    for row in rows:
        arch = row["mimari"].replace("/", "").replace(" ", "")
        variant = row["varyant"].replace("+", "")
        path = orient / f"orient__{arch}__{variant}.npz"
        p = probabilities(path, {"p_off_va": (1152, 4), "p_tr_va": (560, 4),
                                "p_off_te": (796, 4), "p_tr_te": (880, 4), "p_nat": (703, 4)})
        off = rotation_accuracy(p["p_off_te"])
        tr = rotation_accuracy(p["p_tr_te"])
        if off != float(row["OFF_test_dogruluk"]) or tr != float(row["TR_test_dogruluk"]):
            raise ValueError(f"{path.name}: CSV ile tahminler uyuşmuyor")
        print(f"{row['mimari']:17s} {row['varyant']:7s} OFF: %{off:.1f} | Türkçe: %{tr:.1f}")

    files = list(grade.glob("grade__*__s*.npz"))
    if len(files) != 12:
        raise ValueError(f"12 harf koşusu bekleniyor; bulunan: {len(files)}")
    for path in sorted(files):
        probabilities(path, {"p_test": (130, 5), "p_tr": (576, 5)})
    print(f"Harf sınıflandırması: {len(files)} koşunun olasılık dizileri geçerli.")
    print("Not: Nihai OFF v3 ve Türkçe v5 harf etiketleri yok; harf doğruluğu bu kontrolle yeniden hesaplanmaz.")


if __name__ == "__main__":
    main()
