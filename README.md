# Tabular Playground Series — AutoML Classification

A Kaggle Tabular Playground Series (March 2021) project that uses PyCaret AutoML to automatically select and train the best classification model on synthetic tabular data, with a Streamlit web application for predictions.

> **Note:** `train.csv` (74.33 MB) and `test.csv` (49.17 MB) are large files included in this repo. Both are below GitHub's 100 MB per-file limit but may trigger a large-file warning.

---

## English

### About

This project applies PyCaret AutoML to the Kaggle Tabular Playground Series (March 2021) competition dataset — a synthetic tabular dataset with continuous and categorical features designed to explore automated machine learning techniques. PyCaret's model comparison pipeline evaluates multiple classifiers and selects the best-performing model, which is then saved and served through a Streamlit web app.

### Features

- Binary classification on synthetic tabular data
- PyCaret AutoML model selection and training
- Saved best model: `best_automl_model.pkl` (0.43 MB)
- Streamlit web app for real-time predictions from user inputs

### Dataset

**Source:** [Kaggle — Tabular Playground Series — Mar 2021](https://www.kaggle.com/c/tabular-playground-series-mar-2021)

| File | Size | Status |
|---|---|---|
| `train.csv` | 74.33 MB | ⚠️ Included (large, may trigger GitHub warning) |
| `test.csv` | 49.17 MB | ⚠️ Included (large) |
| `sample_submission.csv` | 2.06 MB | ✅ Included |
| `submission.csv` | 1.86 MB | ✅ Included |

### Model Architecture / Tech Stack

```
Synthetic Tabular Features
→ PyCaret AutoML (model comparison + selection)
→ Best Classifier (auto-selected)
→ Binary Class Prediction
```

**Tech Stack:** Python · PyCaret · scikit-learn · pandas · NumPy · joblib · Streamlit

### How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

### Requirements

```
pycaret
pandas
numpy
scikit-learn
streamlit
joblib
```

---

## Türkçe

### Hakkında

Bu proje, Kaggle Tabular Playground Serisi (Mart 2021) yarışma veri setine PyCaret AutoML uygular. Otomatik makine öğrenimi tekniklerini keşfetmek için tasarlanmış sentetik bir tablo veri setidir. PyCaret'in model karşılaştırma hattı birden fazla sınıflandırıcıyı değerlendirir ve en iyi performans gösteren modeli seçer; bu model kaydedilerek bir Streamlit web uygulamasıyla sunulur.

> **Not:** `train.csv` (74,33 MB) ve `test.csv` (49,17 MB) bu repoya dahil edilmiş büyük dosyalardır. Her ikisi de GitHub'ın dosya başına 100 MB sınırının altında olmakla birlikte büyük dosya uyarısını tetikleyebilir.

### Özellikler

- Sentetik tablo verisi üzerinde ikili sınıflandırma
- PyCaret AutoML model seçimi ve eğitimi
- Kaydedilen en iyi model: `best_automl_model.pkl` (0,43 MB)
- Kullanıcı girdilerinden gerçek zamanlı tahmin için Streamlit web uygulaması

### Veri Seti

**Kaynak:** [Kaggle — Tabular Playground Serisi — Mar 2021](https://www.kaggle.com/c/tabular-playground-series-mar-2021)

| Dosya | Boyut | Durum |
|---|---|---|
| `train.csv` | 74,33 MB | ⚠️ Dahil (büyük, GitHub uyarısı verebilir) |
| `test.csv` | 49,17 MB | ⚠️ Dahil (büyük) |
| `sample_submission.csv` | 2,06 MB | ✅ Dahil |
| `submission.csv` | 1,86 MB | ✅ Dahil |

### Model Mimarisi / Teknoloji Yığını

```
Sentetik Tablo Özellikleri
→ PyCaret AutoML (model karşılaştırma + seçim)
→ En İyi Sınıflandırıcı (otomatik seçilir)
→ İkili Sınıf Tahmini
```

**Teknoloji Yığını:** Python · PyCaret · scikit-learn · pandas · NumPy · joblib · Streamlit

### Nasıl Çalıştırılır

```bash
pip install -r requirements.txt
streamlit run app.py
```

### Gereksinimler

```
pycaret
pandas
numpy
scikit-learn
streamlit
joblib
```
