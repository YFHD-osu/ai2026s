# HW06 — ComfyUI 角色生成與多關鍵幀動畫（GIF）

> 於本地 ComfyUI 環境建置動畫生成工作流，結合 Checkpoint 與 LoRA 生成角色靜態圖，並透過多關鍵幀提示詞（Keyframed Prompts）生成三組完整角色動畫 GIF（跳傘、跑步、吃義大利麵）。

- **線上預覽**：[hw06/index.html](https://yfhd-osu.github.io/ai2026s/hw06/index.html)

## 📁 檔案說明

| 檔案 | 說明 |
| :--- | :--- |
| [`index.html`](index.html) | 作業展示網頁、逐幀提示詞設定與心得報告 |
| [`0.png`](0.png) | ComfyUI 動畫工作流環境設定截圖 |
| [`1.png`](1.png)、[`2.png`](2.png)、[`3.png`](3.png) | 生成之角色靜態圖（3 組） |
| [`1.gif`](1.gif) | 角色動畫 1：高空跳傘與安全著陸（0 ~ 110 幀） |
| [`2.gif`](2.gif) | 角色動畫 2：運動員慢跑至衝刺（0 ~ 110 幀） |
| [`3.gif`](3.gif) | 角色動畫 3：西裝男子享用義大利麵（0 ~ 110 幀） |

## ⚙️ 使用模型

- **Checkpoint**：[based66_v30](https://civitai.com/models/61643?modelVersionId=67841)
- **LoRA**：[chibi-laugh](https://civitai.com/models/69977/chibi-laugh)
- **Negative Prompt**：`(bad quality, worst quality:1.2, nsfw)`
