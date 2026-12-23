<div align="center">

# 🎨 2026 春季生成式人工智慧課程作品集（ai2026s）

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Live-2ea44f?style=for-the-badge&logo=githubpages&logoColor=white)](https://yfhd-osu.github.io/ai2026s/)
[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-LPIPS%20%2F%20FontDiffuser-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)](https://pytorch.org/)
[![ComfyUI](https://img.shields.io/badge/ComfyUI-Image%20%26%20Video-6A4C9C?style=for-the-badge)](https://github.com/comfyanonymous/ComfyUI)
[![SIL OFL](https://img.shields.io/badge/Fonts-SIL%20OFL-lightgrey?style=for-the-badge)](https://openfontlicense.org/)

**學號 `113590021` 的生成式 AI 課程完整作業、字型製作管線程式碼與視覺化作品集。**

[線上作品集](https://yfhd-osu.github.io/ai2026s/) · [作業總覽](#-作業總覽) · [字型製作流程](#-手寫字型與-ai-生成管線) · [大型資產 Releases](#-大型資產下載github-releases) · [目錄結構](#-專案目錄結構)

</div>

---

## 💡 專案簡介

> 本倉庫收錄 2026 春季生成式人工智慧課程（`ai2026s`）的全部作業網頁、手寫字型數位化與向量化管線程式碼、FontDiffuser 字集篩選工具、手寫字相似度分析腳本（SSIM / LPIPS），以及 ComfyUI 文生圖與動畫生成成果。

- **作者**：YFHD-osu（學號 `113590021`）
- **線上展示頁**：[https://yfhd-osu.github.io/ai2026s/](https://yfhd-osu.github.io/ai2026s/)
- **字型授權**：本倉庫產出之個人手寫與 AI 生成字型採 SIL Open Font License (OFL) 開源授權。

---

## 📚 作業總覽

| 作業 | 主題 | 核心工具 / 技術 | 說明文件 | 線上預覽 |
| :---: | :--- | :--- | :---: | :---: |
| **hw00** | AI 生成個人大頭照與作品集建置 | Microsoft Copilot、GitHub Pages | [hw00/README.md](hw00/README.md) | [網頁](https://yfhd-osu.github.io/ai2026s/hw00/index.html) |
| **hw01** | 八大類手寫稿紙製作與原稿留存 | Xournal++ (`.xopp`)、PDF 原稿 | [hw01/README.md](hw01/README.md) | [網頁](https://yfhd-osu.github.io/ai2026s/hw01/index.html) |
| **hw02** | 手寫稿紙裁切、向量化與個人字型封裝 | OpenCV、Potrace、picosvg、FontForge | [hw02/README.md](hw02/README.md) | [網頁](https://yfhd-osu.github.io/ai2026s/hw02/index.html) |
| **hw03** | FontDiffuser AI 字體包生成（MOE / Big5 / Noto） | FontDiffuser (RTX 3060 Ti)、字集篩選工具 | [hw03/README.md](hw03/README.md) | [網頁](https://yfhd-osu.github.io/ai2026s/hw03/index.html) |
| **hw04** | 手寫字「秋」相似度比較與互動視覺化 | PyTorch LPIPS、scikit-image SSIM、D3.js | [hw04/README.md](hw04/README.md) | [網頁](https://yfhd-osu.github.io/ai2026s/hw04/index.html) |
| **hw05** | ComfyUI 文生圖與 Checkpoint / LoRA 風格實驗 | ComfyUI、Illustrious XL、LoRA | [hw05/README.md](hw05/README.md) | [網頁](https://yfhd-osu.github.io/ai2026s/hw05/index.html) |
| **hw06** | ComfyUI 角色生成與多關鍵幀動畫（GIF） | ComfyUI、based66_v30、chibi-laugh LoRA | [hw06/README.md](hw06/README.md) | [網頁](https://yfhd-osu.github.io/ai2026s/hw06/index.html) |

---

## 🛠️ 手寫字型與 AI 生成管線

`hw01` 至 `hw04` 構成一條完整的「紙本／電子手寫 → 向量字型 → AI 擴充全字集 → 相似度分析」工作流：

```mermaid
flowchart LR
    A["hw01: 手寫 8 份稿紙<br/>(PDF / XOPP)"] --> B["hw02/crop_paper<br/>旋轉校正與單字裁切"]
    B --> C["hw02/glyph_vector<br/>清理挑選 + Potrace + picosvg"]
    C --> D["hw02/font_packager<br/>SVG 合併 + FontForge 封裝"]
    D --> E["hw03: FontDiffuser 推論<br/>+ dataset_filter 字集分類"]
    E --> F["hw04/compare_similarity<br/>LPIPS & SSIM + D3.js 視覺化"]
```

---

## 📦 大型資產下載（GitHub Releases）

> [!IMPORTANT]
> 為避免 Git 歷史紀錄膨脹（原始工作資料夾總計約 3.4 GB），所有大型中間資料集、原始字集 PNG、向量檔與 FontForge `.sfd` 專案檔皆排除於 Git 追蹤之外，並獨立封裝提供於 [GitHub Releases](https://github.com/YFHD-osu/ai2026s/releases)。

| Release 壓縮檔 | 對應作業 | 內容說明 |
| :--- | :---: | :--- |
| `hw02-cropped-glyphs.zip` | `hw02` | `02-1_crop_paper/crop/` 裁切完成的八大類手寫字元 PNG |
| `hw02-vectorized-svg-pico.zip` | `hw02` | Potrace 輸出 `output/`、picosvg 簡化 `pico/` 與重複字審核集 `to_be_reviewed/` |
| `hw03-fonts-113590021.zip` | `hw03` | `113590021` 完整字型專案（MOE / Big5 / Noto 之 `.sfd`、`.svg`、`.ttf`、`.woff2`） |
| `hw03-dataset-full-21502.zip` | `hw03` | FontDiffuser 完整推論與手寫合併字集（21,502 張 PNG，可透過 `hw03/dataset_filter/main.py` 篩選） |
| `hw03-dataset-noto-300px.zip` | `hw03` | 經 `cvrt.py` 縮放至 300×300 之 NotoSans 20,740 字集 PNG |

> [!NOTE]
> 可重新下載的第三方工具（如 `FontForge AppImage`、`potrace`、`picosvg`、`poppler`）與 Python 虛擬環境 `.venv` 均未納入備份，請依各子目錄 `README.md` 指引安裝。

---

## 🚀 快速開始

```bash
# 1. 複製專案
git clone git@github.com:YFHD-osu/ai2026s.git
cd ai2026s

# 2. 建立 Python 虛擬環境（執行 hw02 / hw03 / hw04 腳本用）
python3 -m venv .venv
source .venv/bin/activate

# 3. 依需求安裝對應作業套件，例如 hw02 裁切與向量化或 hw04 相似度計算：
pip install -r hw02/crop_paper/requirements.txt
pip install -r hw04/compare_similarity/requirements.txt
```

---

## 📂 專案目錄結構

<details>
<summary>展開查看完整目錄樹</summary>

```text
ai2026s/
├── index.html                  # GitHub Pages 入口（自動導向 hw00/index.html）
├── README.md                   # 本說明文件
├── .gitignore                  # 排除大型資料集、工具與暫存檔
├── Midrerm/                    # 期中報告 PDF
├── hw00/                       # 作業 00：AI 大頭照與作品集首頁
├── hw01/                       # 作業 01：八類手寫稿紙原稿（PDF / XOPP / 預覽圖）
├── hw02/                       # 作業 02：個人手寫字型與完整處理程式
│   ├── 113590021.{ttf,woff2}   # 個人手寫字型成品
│   ├── crop_paper/             # 稿紙轉圖、旋轉校正、方框裁切腳本與 CP950 對應表
│   ├── glyph_vector/           # 重複字清理、300px 縮放、Potrace、picosvg 腳本
│   └── font_packager/          # SVG 合併與 Y 軸翻轉腳本（供 FontForge 封裝）
├── hw03/                       # 作業 03：FontDiffuser 生成字體包
│   ├── {MOE,Big5,noto}113590021.{ttf,woff2}
│   └── dataset_filter/         # 依字集清單篩選 PNG 與缺字檢查工具
├── hw04/                       # 作業 04：手寫字「秋」SSIM / LPIPS 相似度比較
│   ├── index.html / hover.html # D3.js 互動式散點圖網頁
│   ├── results.csv / img/      # 全班 51 位同學比對數據與樣本圖
│   └── compare_similarity/     # LPIPS / SSIM 計算與靜態散點圖繪製腳本
├── hw05/                       # 作業 05：ComfyUI 文生圖（Checkpoint & LoRA）
└── hw06/                       # 作業 06：ComfyUI 角色圖片與多關鍵幀動畫（GIF）
```

</details>
