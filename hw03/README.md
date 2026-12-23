# HW03 — FontDiffuser 生成式 AI 全字集字體包

> 使用本地 GPU（RTX 3060 Ti，單字推論約 2.4s ~ 3s）執行 **FontDiffuser** 擴散模型推論，模仿個人手寫風格生成完整中文字體包，並分別封裝為 **教育部常用字（MOE 4808）**、**Big5 全字集** 與 **NotoSans 字集** 三套 SIL 開源字型。

- **線上預覽**：[hw03/index.html](https://yfhd-osu.github.io/ai2026s/hw03/index.html)

## 📁 檔案結構

```text
hw03/
├── index.html                  # 作業展示頁（套用自製字型展示 MOE / Big5 全字集）
├── MOE113590021.{ttf,woff2}    # 教育部 4808 常用字字體包
├── Big5113590021.{ttf,woff2}   # Big5 全字集字體包
├── noto113590021.{ttf,woff2}   # NotoSans 擴充字體包
├── ckpt_prtsc.png              # FontDiffuser 訓練 Checkpoint 截圖
├── 5000ckpt_content_prtsc.png  # 5000 steps 推論對照截圖
└── dataset_filter/             # 字集分類與缺字檢查工具
    ├── main.py                 # 依指定字集清單從 final_dataset/ 篩選對應 U+XXXX.png
    ├── 1_MOE4808_newline.txt   # 教育部 4808 常用字清單
    ├── 2_big5_newline.txt      # Big5 字集清單
    ├── 3_notosanschar_newline.txt # NotoSans 字集清單
    └── missing.txt             # 記錄缺失字元（如空白控制字元）
```

## 🚀 字集篩選工具使用方式

從 [GitHub Releases](https://github.com/YFHD-osu/ai2026s/releases) 下載 `hw03-dataset-full-21502.zip` 並解壓至 `hw03/dataset_filter/final_dataset/` 後：

```bash
cd hw03/dataset_filter
mkdir -p moe
python main.py
```

腳本會依 `1_MOE4808_newline.txt`（可於 `main.py` 切換為 Big5 或 NotoSans 清單）比對 `final_dataset/U+XXXX.png`，複製對應字元圖並將缺字寫入 `missing.txt`。後續可接續 `hw02/glyph_vector/` 與 `hw02/font_packager/` 完成向量化與字型封裝。

## 📦 大型資產（GitHub Releases）

- `hw03-fonts-113590021.zip`：MOE / Big5 / Noto 三套字型的完整 FontForge 專案（`.sfd`）、合併 SVG（`fontpico*.svg`）與 `.ttf` / `.woff2`
- `hw03-dataset-full-21502.zip`：完整 21,502 字生成字元 PNG 資料集
- `hw03-dataset-noto-300px.zip`：縮放至 300×300 的 NotoSans 20,740 字集 PNG
