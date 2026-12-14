"""小米便签开源软件维护 — 汇报 PPT 构建脚本（10 页 / 8 分钟）。

视觉参照 PPTLibrary T002「蓝线简约中文答辩」：
白底、宋体标题、细线分隔、#316A96 单色强调。

    python prepare_assets.py        # 先准备截图
    python build.py                 # -> 小米便签开源软件维护.pptx
"""

from __future__ import annotations

import argparse
from pathlib import Path

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN

from office_kit.deck import Deck

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "assets"
FOOTER = "MiCode/Notes · 开源软件维护实践"

# T002 色板与字体
INK = "263641"
MUTED = "63717E"
BLUE = "316A96"
BLUE_MID = "5E99C3"
LINE_LIGHT = "AEC9DA"
HAIRLINE = "E4E9ED"
PANEL = "F7F9FA"
WHITE = "FFFFFF"
SERIF = "Noto Serif SC"
SANS = "Noto Sans SC"

X0, X1 = 0.78, 12.54
CW = X1 - X0


# ----------------------------------------------------------------------
# 页面骨架
# ----------------------------------------------------------------------

def header(d: Deck, s, section: str, title: str) -> None:
    d.text(s, X0, 0.37, 7.0, 0.22, section, size=10, color=BLUE, font=SANS)
    d.text(s, 11.7, 0.34, 0.84, 0.22, f"{d.page:02d}", size=10, color=MUTED,
           font=SANS, align=PP_ALIGN.RIGHT)
    d.text(s, X0, 0.88, CW, 0.68, title, size=29, color=INK, font=SERIF,
           line_spacing=1.0)
    d.line(s, X0, 1.68, X1, 1.68, color=BLUE, width=1.5)


def footer(d: Deck, s) -> None:
    d.line(s, X0, 7.07, X1, 7.07, color=HAIRLINE, width=0.75)
    d.text(s, X0, 7.14, 8.0, 0.18, FOOTER, size=8, color=MUTED, font=SANS)
    d.text(s, 11.7, 7.12, 0.84, 0.2, f"{d.page:02d}", size=9, color=MUTED,
           font=SANS, align=PP_ALIGN.RIGHT)


def kicker(d: Deck, s, x: float, y: float, text: str, w: float = 6.0) -> None:
    d.text(s, x, y, w, 0.3, text, size=13, bold=True, color=BLUE, font=SANS)


def stat(d: Deck, s, x: float, y: float, w: float, value: str, label: str,
         note: str, value_size: int = 36, value_h: float = 0.8) -> None:
    d.text(s, x, y, w, value_h, value, size=value_size, color=BLUE, font=SERIF,
           line_spacing=1.0, anchor=MSO_ANCHOR.BOTTOM)
    d.line(s, x, y + value_h + 0.08, x + w - 0.22, y + value_h + 0.08,
           color=LINE_LIGHT, width=0.75)
    d.text(s, x, y + value_h + 0.18, w, 0.28, label, size=14, color=INK, font=SANS)
    d.text(s, x, y + value_h + 0.50, w - 0.1, 0.42, note, size=10, color=MUTED,
           font=SANS, line_spacing=1.2)


def row(d: Deck, s, x: float, y: float, w: float, num: str, head: str, body: str,
        num_size: int = 18, head_size: int = 13, body_size: float = 10.2,
        body_h: float = 0.5) -> None:
    d.text(s, x, y + 0.02, 0.6, 0.36, num, size=num_size, color=BLUE, font=SERIF)
    d.text(s, x + 0.64, y, w - 0.64, 0.3, head, size=head_size, bold=True,
           color=INK, font=SANS)
    d.text(s, x + 0.64, y + 0.32, w - 0.64, body_h, body, size=body_size,
           color=MUTED, font=SANS, line_spacing=1.25)


def frame(d: Deck, s, x: float, y: float, w: float, h: float) -> None:
    d.rect(s, x, y, w, h, fill=WHITE, line=LINE_LIGHT, lw=0.75, radius=0.0,
           shape=MSO_SHAPE.RECTANGLE)


def phone(d: Deck, s, name: str, x: float, y: float, w: float,
          caption: str | None = None) -> None:
    h = w / 0.495
    frame(d, s, x, y, w + 0.18, h + 0.18)
    d.picture(s, str(ASSETS / name), x + 0.09, y + 0.09, w=w)
    if caption:
        d.text(s, x, y + h + 0.22, w + 0.2, 0.4, caption, size=10, color=MUTED,
               font=SANS, line_spacing=1.2)


def corner_marks(d: Deck, s) -> None:
    for i in range(3):
        d.line(s, 0.38 + i * 0.15, 0.36, 1.35 + i * 0.15, 0.03,
               color=BLUE_MID, width=0.75)
        d.line(s, 11.78 + i * 0.15, 7.26, 12.82 + i * 0.15, 6.91,
               color=BLUE_MID, width=0.75)


# ----------------------------------------------------------------------
# 页面
# ----------------------------------------------------------------------

def cover(d: Deck) -> None:
    s = d.slide(WHITE)
    corner_marks(d, s)
    d.text(s, 0.9, 0.72, 8.0, 0.3, "2026 · 开源软件维护实践", size=14,
           color=BLUE, font=SANS)
    d.line(s, 4.85, 1.31, 8.48, 1.31, color=LINE_LIGHT, width=0.75)
    d.text(s, 1.2, 1.95, 10.93, 1.0, "小米便签开源软件维护", size=42, color=INK,
           font=SERIF, align=PP_ALIGN.CENTER, line_spacing=1.0)
    d.text(s, 2.06, 3.15, 9.2, 0.5,
           "泛读 · 标注 · 维护 —— 从 Eclipse 工程到 Android 17",
           size=20, color=MUTED, font=SANS, align=PP_ALIGN.CENTER)
    d.line(s, 2.45, 4.12, 10.88, 4.12, color=BLUE, width=1.5)
    d.text(s, 2.53, 4.55, 8.38, 0.4, "小组成员：袁晨昕　·　刘嘉　·　罗奕峰",
           size=16, color=INK, font=SANS, align=PP_ALIGN.CENTER)
    d.text(s, 2.53, 5.08, 8.38, 0.4, "课程：阅读、分析和维护开源软件",
           size=16, color=INK, font=SANS, align=PP_ALIGN.CENTER)
    d.text(s, 4.23, 6.35, 4.9, 0.3, "2026 年 12 月", size=14, color=MUTED,
           font=SANS, align=PP_ALIGN.CENTER)
    d.notes(s, "开场一句话：我们维护的是小米开源的便签应用 MiCode/Notes，"
               "原始工程是 Eclipse 时代的，今天讲四件事：读懂它、修好它、给它加功能、证明它真的能跑。")


def arch_page(d: Deck) -> None:
    s = d.slide(WHITE)
    header(d, s, "01 背景", "原始功能与核心架构")
    kicker(d, s, X0, 1.86, "原始包结构：8 个 Java 包 / 39 个文件 / 10,001 行", w=7.6)
    d.picture(s, str(ASSETS / "package_original.png"), X0, 2.22, w=7.55)
    kicker(d, s, X0, 5.16, "核心数据链", w=4.0)
    d.rect(s, X0, 5.5, 7.55, 1.28, fill=PANEL, line=LINE_LIGHT, lw=0.75,
           radius=0.0, shape=MSO_SHAPE.RECTANGLE)
    d.rect(s, X0, 5.5, 0.05, 1.28, fill=BLUE, line=None,
           shape=MSO_SHAPE.RECTANGLE)
    d.text(s, X0 + 0.22, 5.66, 7.1, 0.95,
           "UI → WorkingNote（编辑期聚合）→ Note（差量提交）→ ContentResolver\n"
           "→ NotesProvider → SQLite（触发器维护摘要与文件夹计数）",
           size=11, color=INK, font=SANS, line_spacing=1.45)
    d.line(s, 8.5, 2.18, 8.5, 6.2, color=LINE_LIGHT, width=0.75)
    kicker(d, s, 8.72, 1.86, "用例模型", w=3.6)
    d.picture(s, str(ASSETS / "use_case_original.png"), 9.4, 2.22, w=2.5)
    d.text(s, 8.72, 6.3, 3.7, 0.5,
           "9 组功能：便签 / 文件夹 / 搜索 / 提醒 / 微件 / 通话便签 / 导出 / 云同步 / 设置",
           size=10, color=MUTED, font=SANS, line_spacing=1.25)
    footer(d, s)
    d.notes(s, "这一页带过：原始应用功能完整，分层清楚；问题不在功能，在它停留在 2014 年的 Android 上。")


def annotation_page(d: Deck) -> None:
    s = d.slide(WHITE)
    header(d, s, "02 标注", "代码阅读与四级标注")
    stats = [("38", "个原始类", "全部覆盖"), ("3,080", "行新增注释", "只加不改"),
             ("5,135", "行代码被覆盖", "方法级 + 块级"), ("0", "删除行", "脚本校验通过")]
    x = X0
    for value, label, note in stats:
        stat(d, s, x, 1.95, 2.62, value, label, note, value_size=34)
        x += 2.94
    kicker(d, s, X0, 3.92, "四级口径（示例）", w=5.0)
    rows = [
        ("类级：", "NotesDatabaseHelper——建表、10 个触发器与 v1→v4 升级的唯一入口。"),
        ("方法级：", "WorkingNote.saveNote——返回值语义、空便签不落库、三类拦截。"),
        ("块级：", "触发器 SQL——UPDATE OF parent_id 值不变也会触发，级联删除不递归。"),
        ("语句级：", "Contact.getContact——replace 的 + 占位符、游标只取首行的原因。"),
    ]
    y = 4.28
    for head, body in rows:
        d.rich(s, X0, y, 6.7, 0.66, [
            {"runs": [(head, dict(size=10.5, bold=True, color=INK, font=SANS)),
                      (body, dict(size=10, color=MUTED, font=SANS))],
             "line_spacing": 1.3},
        ])
        d.line(s, X0, y + 0.46, 7.48, y + 0.46, color=HAIRLINE, width=0.75)
        y += 0.54
    d.rect(s, 7.7, 3.92, 4.84, 2.62, fill=PANEL, line=LINE_LIGHT, lw=0.75,
           radius=0.0, shape=MSO_SHAPE.RECTANGLE)
    d.text(s, 7.95, 4.06, 4.4, 0.3, "标注中发现的真实缺陷", size=13, bold=True,
           color=BLUE, font=SANS)
    d.bullets(s, 7.95, 4.44, 4.35, 1.95, [
        "TaskList.addChildTask 前驱兄弟指向自己",
        "WorkingNote.saveNote 忽略 syncNote 返回值",
        "数据库 v1 直升 v4 的升级路径不可用",
        "ResourceParser 兜底分支返回索引常量",
        "DateTimePicker 24 小时制折算依赖 mIsAm",
        "GTaskSyncService 对 null Intent 无保护",
    ], size=10, color=MUTED, bullet_color=BLUE, gap=4, font=SANS)
    footer(d, s)
    d.notes(s, "强调两点：标注不只是写注释，是倒逼理解；统计是脚本算的，不是手抄。"
               "发现的缺陷只记录不改，留给维护项统一处理。")


def modernization_page(d: Deck) -> None:
    s = d.slide(WHITE)
    header(d, s, "03 修复", "问题一：老工程跑不起来")
    rows = [
        ("没有构建脚本", "Eclipse ADT 结构 → Gradle 9.2.1 + AGP 9 迁移，工程可构建。"),
        ("装不上", "无 targetSdk，Android 14+ 拒绝安装；补 targetSdk 34。"),
        ("构建失败", "带 intent-filter 的组件缺 android:exported，target 31+ 直接报错。"),
        ("运行崩溃", "PendingIntent 未指定可变性、动态广播未设导出标志，逐处修复。"),
        ("API 已移除", "Apache HttpClient 与 setLatestEventInfo 在新系统不存在。"),
        ("依赖已下线", "Google Tasks 后端关闭——同步入口退役，源码保留不接入 UI。"),
    ]
    y = 2.0
    for i, (head, body) in enumerate(rows, 1):
        row(d, s, X0, y, 8.1, f"{i:02d}", head, body)
        if i < len(rows):
            d.line(s, X0, y + 0.74, 8.1, y + 0.74, color=HAIRLINE, width=0.75)
        y += 0.78
    phone(d, s, "raw_shot_list.png", 9.55, 1.98, 2.1,
          caption="迁移后：Android 17 正常运行")
    footer(d, s)
    d.notes(s, "这是六个维护项里工作量最大的一项：从装不上到能跑通，"
               "每一步都是 Android 版本演进的硬约束。")


def provider_page(d: Deck) -> None:
    s = d.slide(WHITE)
    header(d, s, "03 修复", "问题二：数据安全与导出失效")
    rows = [
        ("Provider 裸奔", "未设 exported 与权限，任意应用可读写全部便签 → 收紧为应用内访问。"),
        ("SQL 拼接", "条件用字符串拼接、replaceFirst 构造 → 抽出 ProviderSql，全部参数绑定。"),
        ("导出失效", "写外部存储根目录 + 默认字符集 → Android 10+ 失败、中文乱码。"),
        ("M3 方案", "SAF 选择位置 + UTF-8 导出；JSON 全量备份/恢复，坏文件不改动数据。"),
    ]
    y = 2.0
    for i, (head, body) in enumerate(rows, 1):
        row(d, s, X0, y, 8.1, f"{i:02d}", head, body)
        if i < len(rows):
            d.line(s, X0, y + 0.86, 8.1, y + 0.86, color=HAIRLINE, width=0.75)
        y += 0.9
    d.rect(s, X0, 5.66, 8.1, 1.05, fill=PANEL, line=LINE_LIGHT, lw=0.75,
           radius=0.0, shape=MSO_SHAPE.RECTANGLE)
    d.rect(s, X0, 5.66, 0.05, 1.05, fill=BLUE, line=None,
           shape=MSO_SHAPE.RECTANGLE)
    d.text(s, X0 + 0.22, 5.8, 7.7, 0.82,
           "SonarQube 两个 CRITICAL 随修复消失：\n"
           "S5322 动态广播接收器无权限 · S5324 敏感数据写外部存储",
           size=10.5, color=INK, font=SANS, line_spacing=1.35)
    phone(d, s, "raw_shot_editor.png", 9.55, 1.98, 2.1,
          caption="编辑页：字号 / 背景色 / 提醒")
    footer(d, s)
    d.notes(s, "安全问题的展示价值在于：人工分析和 SonarQube 各自独立地指出了同样两处 CRITICAL，"
               "修完之后评级从 D 升到 C。")


def reminder_trash_page(d: Deck) -> None:
    s = d.slide(WHITE)
    header(d, s, "04 拓展", "提醒、通知与可恢复删除")
    phone(d, s, "raw_shot_notification.png", X0, 1.95, 2.05,
          caption="M4 通知：渠道 + 动作 + 回跳")
    phone(d, s, "raw_shot_trash.png", 10.3, 1.95, 2.05,
          caption="M5 回收站：恢复 / 彻底删除 / 清空")
    rows = [
        ("M4 提醒重构", "精确闹钟权限适配；通知渠道与动作按钮；开机重排全部提醒。"),
        ("M9 重复提醒", "每天 / 每周 / 工作日三档，到点自动推进下一次；"
                        "改系统时间的补偿路径做了幂等，不会一次跳两天。"),
        ("M5 回收站", "删除改为软删除；支持恢复、彻底删除、清空回收站。"),
        ("文件夹保护", "删除文件夹时按层级进入回收站，恢复后回到原位置。"),
    ]
    y = 2.0
    for i, (head, body) in enumerate(rows, 1):
        row(d, s, 3.3, y, 6.7, f"{i:02d}", head, body)
        if i < len(rows):
            d.line(s, 3.3, y + 1.02, 10.0, y + 1.02, color=HAIRLINE, width=0.75)
        y += 1.1
    footer(d, s)
    d.notes(s, "提醒这块的坑在 Android 12+ 的精确闹钟和 13+ 的通知权限，"
               "都做了降级路径；M9 在真机拨时钟测试时抓到一个双推进竞态——"
               "系统改时间的补偿和过期闹钟各推进一步，一次跳掉一整天，"
               "靠幂等判断修掉。回收站是软删除，不改变原有列表查询逻辑。")


def ai_page(d: Deck) -> None:
    s = d.slide(WHITE)
    header(d, s, "04 拓展", "AI 摘要与待办提取")
    phone(d, s, "raw_shot_ai.png", 1.05, 1.95, 2.05,
          caption="分析结果：摘要 + 待办清单")
    rows = [
        ("链路", "AiSettings 配置 → AiClient 调 OpenAI 兼容接口 → AiResultParser 解析。"),
        ("离线兜底", "未配置或请求失败时，LocalNoteAnalyzer 用规则提取摘要与待办。"),
        ("安全", "API Key 只存本机、不入数据库；清空入口一键移除。"),
        ("可控", "分析结果先预览，用户确认后才写入便签正文。"),
        ("工程化", "解析与离线规则是纯 Java 类，16 条单测覆盖格式与边界。"),
    ]
    y = 2.0
    for i, (head, body) in enumerate(rows, 1):
        row(d, s, 4.15, y, 8.3, f"{i:02d}", head, body, body_size=11)
        if i < len(rows):
            d.line(s, 4.15, y + 0.78, 12.45, y + 0.78, color=HAIRLINE, width=0.75)
        y += 0.88
    footer(d, s)
    d.notes(s, "这一项是加分项。重点讲三件事：可离线、可回退、确认后才落地。"
               "大模型接口是可选项，不配置也能用。")


def experience_page(d: Deck) -> None:
    s = d.slide(WHITE)
    header(d, s, "04 拓展", "体验增强与团队新功能")
    phone(d, s, "raw_shot_dark.png", X0, 1.92, 2.05, caption="M7 深色模式：三态切换")
    phone(d, s, "raw_shot_pinned.png", 3.06, 1.92, 2.05,
          caption="M8 置顶：图钉标记，排序靠前")
    d.text(s, 5.42, 2.0, 2.85, 0.3, "M7 深色模式", size=13, bold=True, color=INK,
           font=SANS)
    d.text(s, 5.42, 2.36, 2.85, 1.0,
           "跟随系统 / 浅色 / 深色三态切换；只改窗口与控件，便签纸保持浅色。",
           size=10.2, color=MUTED, font=SANS, line_spacing=1.3)
    d.text(s, 5.42, 3.6, 2.85, 0.3, "M8 便签置顶", size=13, bold=True, color=INK,
           font=SANS)
    d.text(s, 5.42, 3.96, 2.85, 1.0,
           "多选批量置顶；置顶状态只存本机，不进备份 JSON。",
           size=10.2, color=MUTED, font=SANS, line_spacing=1.3)
    d.text(s, 5.42, 5.35, 2.85, 0.8, "便签纸始终浅色——\n纸张质感是产品特征。",
           size=11.5, color=BLUE, font=SERIF, line_spacing=1.3)

    d.rect(s, 8.55, 1.92, 3.99, 4.62, fill=PANEL, line=LINE_LIGHT, lw=0.75,
           radius=0.0, shape=MSO_SHAPE.RECTANGLE)
    d.text(s, 8.78, 2.06, 3.6, 0.3, "团队新功能（已合并 develop）", size=13,
           bold=True, color=BLUE, font=SANS)
    d.text(s, 8.78, 2.38, 3.6, 0.26, "标签/搜索 · 统计/排序，均带单测",
           size=10, color=MUTED, font=SANS)
    members = [
        ("刘嘉", "标签系统 + 站内搜索", "给便签打标签、按标签筛选；关键词全局搜索带相关度排序与历史记录。",
         "+1,180 行 · 29 条单测", "raw_shot_search.png", 2.7),
        ("罗奕峰", "正文统计 + 列表排序", "编辑页一键统计字符与行数；列表按编辑或创建时间四向排序。",
         "+153 行 · 9 条单测", "raw_shot_stats.png", 4.62),
    ]
    for name, feature, desc, stat_line, shot, y in members:
        frame(d, s, 8.78, y, 3.54, 1.78)
        d.picture(s, str(ASSETS / shot), 8.9, y + 0.12, w=0.72)
        d.text(s, 9.75, y + 0.1, 2.42, 0.26, name, size=11, bold=True, color=INK,
               font=SANS)
        d.text(s, 9.75, y + 0.38, 2.42, 0.26, feature, size=10, bold=True,
               color=BLUE, font=SANS)
        d.text(s, 9.75, y + 0.7, 2.44, 0.72, desc, size=10, color=MUTED,
               font=SANS, line_spacing=1.25)
        d.text(s, 9.75, y + 1.47, 2.42, 0.24, stat_line, size=10, color=INK,
               font=SANS)
    footer(d, s)
    d.notes(s, "M7/M8 是组长这一轮加的体验项：深色模式按三态切换，但便签纸刻意保持浅色，"
               "因为纸张质感是这个产品的特征；置顶是本地 UI 状态，不进备份。"
               "右侧两位成员的新功能已合并进 develop：刘嘉的标签与搜索改动最深，新加 5 个类、"
               "29 条单测；罗奕峰的统计与排序是纯逻辑小类，9 条单测。")


def class_diagram_page(d: Deck) -> None:
    s = d.slide(WHITE)
    header(d, s, "05 设计", "维护后架构与类设计")
    d.picture(s, str(ASSETS / "class_after.png"), 1.12, 1.98, w=11.1)
    d.text(s, X0, 5.9, CW, 0.7,
           "新增 22 个类全部落在既有分包内：data（ProviderSql、TagStore、TagSql、NoteListSort）\n"
           "· tool（备份、提醒、AI、标签名、搜索 SQL、历史、统计）· ui（回收站、AI 配置、主题）；"
           "成员分支新功能同样按原分层扩展，未引入新模块。",
           size=10.2, color=MUTED, font=SANS, line_spacing=1.35)
    footer(d, s)
    d.notes(s, "设计原则一句话：维护不另起炉灶，在原有分包里扩展；"
               "新增类都是单一职责的小类，纯逻辑类不依赖 Android 框架，所以能单测。")


def closeout_page(d: Deck) -> None:
    s = d.slide(WHITE)
    header(d, s, "06 收束", "验证与团队分工")
    stats = [("78", "条单测", "全部通过", 30),
             ("5.1% → 20.8%", "注释密度", "标注前后", 18),
             ("51 → 40", "Sonar 漏洞", "CRITICAL 2 → 0", 22),
             ("D → C", "安全评级", "修复 S5322/S5324", 24),
             ("2.9% → 2.1%", "重复行密度", "新增代码无复制膨胀", 18)]
    x = X0
    for value, label, note, size in stats:
        stat(d, s, x, 1.94, 2.2, value, label, note, value_size=size, value_h=0.66)
        x += 2.36
    d.rect(s, X0, 3.6, CW, 0.84, fill=PANEL, line=LINE_LIGHT, lw=0.75,
           radius=0.0, shape=MSO_SHAPE.RECTANGLE)
    d.text(s, X0 + 0.24, 3.72, 2.6, 0.3, "演示：25 秒连续操作（录屏）", size=10.5,
           bold=True, color=BLUE, font=SANS)
    d.text(s, X0 + 0.24, 4.04, 11.2, 0.3,
           "新建便签 → 设提醒 → 到点通知 → 回收站恢复 → 导出/备份 → AI 摘要",
           size=10.5, color=INK, font=SANS)
    kicker(d, s, X0, 4.66, "团队分工", w=4.0)
    d.bullets(s, X0, 5.02, 5.9, 1.4, [
        ("袁晨昕（组长）：", "M1–M9 维护代码、标注、PPT 与汇报"),
        ("刘嘉：", "质量分析报告、标签系统与站内搜索"),
        ("罗奕峰：", "UML 图、正文统计与列表排序"),
    ], size=10.2, color=INK, bullet_color=BLUE, gap=6, font=SANS)
    kicker(d, s, 6.9, 4.66, "局限与仓库", w=5.6)
    d.text(s, 6.9, 5.02, 5.64, 1.3,
           "gtask 退役包 36 个旧问题保留未修；Lint 剩余 180 个资源类 Warning 未逐条处理；"
           "AI 仅支持 OpenAI 兼容接口。\n"
           "9 项维护 +3,451 / −1,068 行、33 个文件；成员功能 +1,333 / −16 行；"
           "develop 领先 master 33 个提交；报告、UML、扫描原始数据随交付包提供。",
           size=10, color=MUTED, font=SANS, line_spacing=1.35)
    d.text(s, X0, 6.38, 8.0, 0.4, "谢谢，请老师提问", size=15, color=BLUE,
           font=SERIF)
    footer(d, s)
    d.notes(s, "五个数字按顺序报完就进入录屏，不逐条解释；"
               "如果老师问口径，指向 tools/ 脚本和 Sonar 的 JSON 原始输出。"
               "最后 30 秒讲分工与局限；局限主动说出来，比被问到好。")


def build(out: Path) -> Path:
    d = Deck(title="小米便签开源软件维护", footer_text=FOOTER)
    cover(d)
    arch_page(d)
    annotation_page(d)
    modernization_page(d)
    provider_page(d)
    reminder_trash_page(d)
    ai_page(d)
    experience_page(d)
    class_diagram_page(d)
    closeout_page(d)
    path = d.save(out)
    print(f"built: {path} ({len(d.prs.slides)} slides)")
    return path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build the deck")
    parser.add_argument("-o", "--output",
                        default=str(HERE / "小米便签开源软件维护.pptx"))
    args = parser.parse_args(argv)
    build(Path(args.output))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
