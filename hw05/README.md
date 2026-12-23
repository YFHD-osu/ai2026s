# HW05 — ComfyUI 環境建置與文生圖（Checkpoint & LoRA）

> 建置本地 **ComfyUI** 節點式影像生成環境，進行《葬送的芙莉蓮》角色（芙莉蓮與欣梅爾）文生圖實驗，並比較單純使用 Checkpoint 與疊加多組 LoRA 權重後的風格差異。

- **線上預覽**：[hw05/index.html](https://yfhd-osu.github.io/ai2026s/hw05/index.html)

## 📁 檔案說明

| 檔案 | 說明 |
| :--- | :--- |
| [`index.html`](index.html) | 作業展示網頁、生成參數紀錄與心得報告 |
| [`ComfyUI_screenshot.png`](ComfyUI_screenshot.png) | ComfyUI 節點工作流截圖 |
| [`ComfyUI_0.png`](ComfyUI_0.png) | 僅使用 Checkpoint 生成之成品（1344 × 768） |
| [`ComfyUI_0_og.png`](ComfyUI_0_og.png) | 原始生成對照圖 |
| [`ComfyUI_1.png`](ComfyUI_1.png) | 疊加兩組 LoRA 後之風格生成成品（1344 × 768） |

## ⚙️ 模型與參數設定

- **解析度**：`1344 × 768`
- **Checkpoint**：[Obsession Illustrious XL](https://civitai.com/models/820208/obsession-illustrious-xl)
- **LoRA 1**（Strength `0.5`）：[ma1ma1helmes | Shiiro's Styles | Niji](https://civitai.com/models/1204563/ma1ma1helmes-or-shiiros-styles-or-niji?modelVersionId=1356500)
- **LoRA 2**（Strength `0.45`）：[r754496 | Shiiro's Styles | Niji](https://civitai.com/models/1201355/r754496-or-shiiros-styles-or-niji)
