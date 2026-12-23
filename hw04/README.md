# HW04 — 手寫字「秋」相似度比較（SSIM / LPIPS）與互動視覺化

> 選取漢字「秋」（Unicode `U+79CB`），使用 **LPIPS**（感知相似度，AlexNet）與 **SSIM**（結構相似度）將自己的手寫字（`113590021`）與全班 51 位同學的手寫字進行比對，並透過 D3.js 製作互動式散點圖網頁。

- **線上預覽**：[hw04/index.html](https://yfhd-osu.github.io/ai2026s/hw04/index.html)

## 📁 檔案結構

```text
hw04/
├── index.html                  # 作業展示主頁（內嵌 hover.html 互動圖表）
├── hover.html                  # D3.js v5 互動式散點圖（滑鼠懸停預覽同學字跡）
├── results.csv                 # 全班 51 位同學之 LPIPS 與 SSIM 比對數據
├── img/                        # 網頁載入用之全班「秋」字樣本圖片
└── compare_similarity/         # 相似度計算與靜態繪圖腳本
    ├── c1_excel.py             # 計算 LPIPS (224×224 RGB) 與 SSIM (128×128 灰階)，輸出 excel/results.csv
    ├── c2_plot.py              # 使用 Seaborn / Matplotlib 繪製靜態散點圖
    ├── requirements.txt        # Python 套件需求（torch, lpips, scikit-image, pandas 等）
    ├── mine/113590021.png      # 個人手寫「秋」字樣本
    └── 79CB/                   # 全班手寫「秋」字樣本集
```

## 🚀 執行方式

```bash
cd hw04/compare_similarity
pip install -r requirements.txt

# 1. 計算 LPIPS 與 SSIM，結果輸出至 excel/results.csv
python c1_excel.py

# 2. 繪製靜態散點圖（輸出至 excel/results.png）
python c2_plot.py
```

## 📊 指標說明

- **SSIM（Structural Similarity Index）**：範圍 `0 ~ 1`，數值越高代表結構越相似（自身為 `1.0`）。
- **LPIPS（Learned Perceptual Image Patch Similarity）**：數值越低代表視覺感知越接近（自身為 `0.0`）。
