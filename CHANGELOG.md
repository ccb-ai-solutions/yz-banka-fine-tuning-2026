# Değişiklik kaydı

Yayımlanmış bir sürüm sonradan sessizce değiştirilmez. Her düzeltme tarihiyle buraya yazılır ve yeni bir sürüm olarak
yayımlanır. Bir hata görürseniz lütfen bir issue açın.

Atıf için bütün sürümleri kapsayan [10.5281/zenodo.24786451](https://doi.org/10.5281/zenodo.24786451) DOI'si kullanılır; her sürümün kendi DOI'si o
sürümün başlığının altında.

## 1.0.0 — 2026-12-03

Bu sürümün DOI'si [10.5281/zenodo.24786452](https://doi.org/10.5281/zenodo.24786452).

- İlk yayın. Veri seti (train 3.204, validation 310, test_your_documents 255, test_new_documents 440; 1.354 chunk ve
  76 belge), lora-p4 LoRA adapter'ı ile merged ve GGUF sürümleri, eğitim ayarları (`recipe/lora-p4.yaml`), soru
  başına sonuçlar (`results/`; merged ve GGUF sürümlerinin kontrolü ve genel yetenek kontrolü dahil) ve bütün
  tabloları yeniden üreten script (`analysis/recompute.py`).
