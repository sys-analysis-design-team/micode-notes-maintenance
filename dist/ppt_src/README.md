# 小米便签开源软件维护 — PPT 工程

脚本式构建，产物是可编辑 PPTX：文字是文字，图形是原生形状，只有截图是图片。

## 视觉风格：T002 蓝线简约（2026-12-08 重绘）

参照 `D:\AI\Workspace\PPTLibrary\templates\academic\T002_学术答辩_蓝线简约中文_v1.pptx`。
白底、细线分隔、衬线大标题、蓝灰单色系，脚本内以常量固化：

| 令牌 | 值 | 用途 |
|------|----|------|
| `INK` | `263641` | 正文墨色 |
| `MUTED` | `63717E` | 次要文字 |
| `BLUE` / `BLUE_MID` | `316A96` / `5E99C3` | 主蓝 / 次蓝 |
| `LINE_LIGHT` / `HAIRLINE` | `AEC9DA` / `E4E9ED` | 卡片边线 / 页脚发丝线 |
| `PANEL` | `F7F9FA` | 浅面板底色 |
| `SERIF` / `SANS` | Noto Serif SC / Noto Sans SC | 标题、数字 / 正文 |

版式骨架：左上 10pt 章节小标 + 右上页码；29pt 衬线标题；标题下 `BLUE` 粗线（y=1.68）；
页脚发丝线（y=7.07）+ 8pt 页脚文字 + 页码；内容区 X0=0.78 / X1=12.54。
辅助函数：`header / footer / kicker / stat / row / frame / phone / corner_marks`。

## 目录

```
build.py            页面脚本（改这里）
assets/             截图与封面素材（cover_bg.png / screenshot_card.png ...）
小米便签开源软件维护.pptx        构建产物
```

## 用法

```bash
python build.py                  # 生成 小米便签开源软件维护.pptx
officegen review 小米便签开源软件维护.pptx --pdf --images renders --contact renders/contact.png
```

## 页面骨架（10 页）

1. 封面
2. 背景：原始功能与核心架构（已有功能一页带过）
3. 标注：代码阅读与四级标注
4. 修复：M1 老工程现代化
5. 修复：M2/M3 数据安全与导出
6. 拓展：M4 提醒 / M9 重复提醒 / M5 回收站
7. 拓展：M6 AI 摘要
8. 拓展：M7 深色 / M8 置顶 + 团队新功能（罗奕峰正文统计+列表排序、刘嘉标签+站内搜索，含截图）
9. 设计：维护后类图（22 个新增类：主人 15 + 组员 7）
10. 收束：验证数字 + 团队分工 + 局限

每页都有讲稿备注，演示者视图可直接读。

**团队新功能已回填（2026-12-08）**：第 8 页两张卡换成实际功能与截图，第 9 页类图含组员 7 类，
第 10 页数字同步（78 单测 / Lint 180 / Sonar 42 问题）；提交数按推送后的最终口径为
**32**（2026-12-14 修正，原 28 是 12-08 构建时点值）。数字口径见
`tools/count_maintenance.py`、`sh gradlew lintDebug`、`python tools/scan_sonar.py`。

## 截图加工

```python
from office_kit.deck.images import crop_to_file, card_to_file, cover_background_to_file

crop_to_file("raw/home.png", (8, 40, 1032, 580), "assets/home.png")   # 去掉标题栏
card_to_file("assets/home.png", "assets/screenshot_card.png")          # 白卡 + 阴影
cover_background_to_file("assets/cover_bg.png", photo="raw/dashboard.png")
```

## 交付前检查

1. `officegen review 小米便签开源软件维护.pptx --pdf` —— errors 必须为 0；
2. 逐页目检 `renders/`，重点看截图是否被裁掉内容、文字是否压线；
3. `officegen qa 小米便签开源软件维护.pptx --pdf` —— 结构、越界、溢出；
4. 清理文档属性（metadata.clean_pptx_properties），再导出 PDF 随附；
5. PowerPoint 导出的 PDF 会把截图按高保真嵌入（本轮 19 MB），交付前用 Ghostscript 压：
   ```bash
   export MSYS2_ARG_CONV_EXCL='*'
   "D:/Projects/Ghostscript/bin/gswin64c.exe" -sDEVICE=pdfwrite -dCompatibilityLevel=1.7 \
     -dPDFSETTINGS=/printer -dPassThroughJPEGImages=false \
     -dColorImageDownsampleThreshold=1.0 -dGrayImageDownsampleThreshold=1.0 \
     -dNOPAUSE -dQUIET -dBATCH -sOutputFile=out.pdf in.pdf
   ```
   `/printer`（300 dpi）实测 919 KB、投影与打印均清晰。
