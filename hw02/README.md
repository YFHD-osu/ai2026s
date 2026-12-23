# HW02 — 個人手寫體數位化、向量化與字型封裝

> 將 `hw01` 的八份手寫稿紙進行自動轉圖、旋轉校正、單字裁切、重複字清理、Potrace 向量化、picosvg 簡化與 SVG Font 合併，最終透過 FontForge 封裝為可安裝使用的 SIL 開源個人手寫字型（`113590021.ttf` / `113590021.woff2`）。

- **線上預覽**：[hw02/index.html](https://yfhd-osu.github.io/ai2026s/hw02/index.html)

## 📁 專案結構

```text
hw02/
├── index.html              # 字型展示網頁（套用 113590021.woff2 顯示八大類文本）
├── 113590021.ttf           # 個人手寫字型（TrueType）
├── 113590021.woff2         # 個人手寫字型（網頁用 WOFF2）
├── crop_paper/             # Stage 1：PDF 轉 PNG、QR Code 旋轉校正與單字裁切
│   ├── s1_pdf2png.py       # 使用 pdf2image + poppler 將 PDF 轉為高解析度 PNG
│   ├── s1_rotate_page.py   # 偵測右下/左上角 QR Code 計算偏斜角並自動旋轉校正
│   ├── s2_crop_page.py     # 依輪廓偵測方框裁切單字、去噪與重心置中（300×300）
│   ├── paper_resize.py     # 批次裁切圖片底部多餘區域
│   ├── rotation/pdf2png.bat# Windows 批次轉圖腳本
│   ├── CP950/              # 八類稿紙之 Unicode 字序對應 JSON
│   └── requirements.txt    # 套件需求
├── glyph_vector/           # Stage 2：字元去重、縮放與向量化
│   ├── cleaning.py         # 將 crop/ 內重複字歸類至 to_be_reviewed/ 供人工挑選
│   ├── pickone.py          # 合併篩選後與唯一字元至 final_dataset/（U+XXXX.png）
│   ├── cvrt.py             # 批次將 PNG 縮放至 300×300（LANCZOS）
│   ├── potrace.py          # PNG 灰階高斯模糊 + 二值化後呼叫 potrace 轉為 SVG
│   └── run_pico.py         # 多執行緒呼叫 picosvg 簡化所有 SVG 路徑
└── font_packager/          # Stage 3：SVG Font 合併與封裝
    └── merge_svgfont.py    # 合併 pico/*.svg 並翻轉 Y 軸產出 final_font/fontpico.svg
```

## 🚀 執行流程

### 1. 環境安裝
```bash
pip install -r hw02/crop_paper/requirements.txt
# 另需安裝系統工具：poppler (pdftoppm)、potrace、picosvg、FontForge
```

### 2. 稿紙轉圖與單字裁切（`crop_paper/`）
```bash
cd hw02/crop_paper
# 若為電子 PDF 稿紙：
python s1_pdf2png.py
# 若為紙本掃描檔（自動 QR Code 校正）：
python s1_rotate_page.py --name <掃描資料夾名稱>
# 批次裁切八類稿紙至 crop/crop_<類別>/：
python s2_crop_page.py
```

### 3. 字元清理與向量化（`glyph_vector/`）
```bash
cd hw02/glyph_vector
# 1) 將 crop/ 複製到此目錄後，篩出重複字：
python cleaning.py
# 2) 人工刪除 to_be_reviewed/ 中不滿意的重複字後，合併至 final_dataset/：
python pickone.py
# 3) 將 PNG 透過 Potrace 向量化為 output/*.svg：
python potrace.py
# 4) 透過 picosvg 簡化路徑至 pico/*.svg：
python run_pico.py
```

### 4. 合併 SVG Font 與封裝（`font_packager/`）
```bash
cd hw02/font_packager
# 將 pico/ 複製到此目錄後執行：
python merge_svgfont.py
# 最後以 FontForge 開啟 final_font/fontpico.svg，匯出 .ttf 與 .woff2
```

## 📦 大型資產（GitHub Releases）

- `hw02-cropped-glyphs.zip`：裁切後的八大類手寫單字 PNG（`crop/`）
- `hw02-vectorized-svg-pico.zip`：向量化輸出（`output/`、`pico/`、`to_be_reviewed/`）
