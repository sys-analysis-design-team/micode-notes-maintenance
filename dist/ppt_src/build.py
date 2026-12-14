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
    d.notes(s, "开场 15 秒：我们维护的是小米开源的便签应用 MiCode/Notes，原始工程是 Eclipse 时代的。"
               "背景和标注快速带过，重点讲我们修了什么、新增了哪些功能，以及怎么证明它真的能用。")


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


def fix_page(d: Deck) -> None:
    s = d.slide(WHITE)
    header(d, s, "03 修复", "修复：老工程跑起来，数据守得住")
    kicker(d, s, X0, 1.86, "问题一 · 老工程跑不起来（M1）", w=5.6)
    left = [
        ("构建与安装", "Eclipse 结构 → Gradle 9.2.1 + AGP 9；补 targetSdk 34 可安装"),
        ("组件导出", "带 intent-filter 的组件缺 android:exported → 逐处补上"),
        ("运行崩溃", "PendingIntent 可变性、动态广播导出标志逐处修复"),
        ("旧 API 移除", "Apache HttpClient、setLatestEventInfo 已移除 → 替换"),
        ("同步退役", "Google Tasks 后端已关闭 → 入口退役，源码保留"),
    ]
    y = 2.22
    for i, (head, body) in enumerate(left, 1):
        row(d, s, X0, y, 5.6, f"{i:02d}", head, body, num_size=16,
            head_size=12, body_size=9.6, body_h=0.34)
        if i < len(left):
            d.line(s, X0, y + 0.66, X0 + 5.6, y + 0.66, color=HAIRLINE, width=0.75)
        y += 0.70

    kicker(d, s, 6.85, 1.86, "问题二 · 数据安全与导出（M2 / M3）", w=5.6)
    right = [
        ("Provider 裸奔", "未设 exported 与权限，任意应用可读写 → 收紧为应用内访问"),
        ("SQL 拼接", "条件字符串拼接 → ProviderSql 全部参数绑定"),
        ("导出失效", "写外部存储根目录 + 默认字符集 → SAF + UTF-8"),
        ("JSON 备份", "TXT 导出 + JSON 全量备份/恢复；坏文件、空文件不改数据"),
    ]
    y = 2.22
    for i, (head, body) in enumerate(right, 1):
        row(d, s, 6.85, y, 5.6, f"{i:02d}", head, body, num_size=16,
            head_size=12, body_size=9.6, body_h=0.34)
        if i < len(right):
            d.line(s, 6.85, y + 0.66, 12.45, y + 0.66, color=HAIRLINE, width=0.75)
        y += 0.70

    d.rect(s, X0, 5.86, CW, 0.86, fill=PANEL, line=LINE_LIGHT, lw=0.75,
           radius=0.0, shape=MSO_SHAPE.RECTANGLE)
    d.rect(s, X0, 5.86, 0.05, 0.86, fill=BLUE, line=None,
           shape=MSO_SHAPE.RECTANGLE)
    d.text(s, X0 + 0.22, 5.98, 11.2, 0.62,
           "SonarQube CRITICAL 2 → 0：S5322 动态广播无权限 · S5324 敏感数据写外部存储；\n"
           "安全评级 D → C。修复后 Android 17 模拟器全功能回归通过。",
           size=10.5, color=INK, font=SANS, line_spacing=1.35)
    footer(d, s)
    d.notes(s, "修复合并一页讲，约 50 秒：M1 让它能装能跑——Gradle 迁移、targetSdk、exported、"
               "PendingIntent 和旧 API 逐项处理，下线的 GTask 同步直接退役；"
               "M2/M3 让它安全——Provider 收紧、SQL 参数化、SAF 导出和 JSON 备份。"
               "两个 SonarQube CRITICAL 随之消失，安全评级 D 升 C。")


def reminder_page(d: Deck) -> None:
    s = d.slide(WHITE)
    header(d, s, "04 新功能 ①", "提醒体系：到点必响，重复自动排")
    rows = [
        ("M4 通知重构", "精确闹钟与通知权限逐项适配；通知带动作按钮，\n点击回到便签。"),
        ("可靠调度", "开机后自动重排全部提醒；改期、取消、重启\n持久化均实测通过。"),
        ("M9 重复提醒", "每天 / 每周 / 工作日三档，触发后自动推进下一次。"),
        ("竞态修复", "改系统时间的补偿与过期闹钟各推一步 →\n幂等判断，不会一次跳两天。"),
    ]
    y = 2.16
    for i, (head, body) in enumerate(rows, 1):
        row(d, s, X0, y, 4.35, f"{i:02d}", head, body, num_size=16,
            head_size=12, body_size=9.8, body_h=0.52)
        if i < len(rows):
            d.line(s, X0, y + 0.90, 5.13, y + 0.90, color=HAIRLINE, width=0.75)
        y += 0.94
    d.text(s, X0, 5.98, 4.3, 0.8, "旧版提醒在新系统直接失效——\n现在是可依赖的提醒。",
           size=12, color=BLUE, font=SERIF, line_spacing=1.3)
    phone(d, s, "raw_shot_picker.png", 5.35, 1.95, 2.0, caption="① 选定日期与时间")
    phone(d, s, "raw_shot_repeat.png", 7.83, 1.95, 2.0,
          caption="② 重复：每天 / 每周 / 工作日")
    phone(d, s, "raw_shot_notification.png", 10.31, 1.95, 2.0,
          caption="③ 到点通知，点击回到便签")
    footer(d, s)
    d.notes(s, "新功能部分第一页：提醒。三张图按操作顺序：选日期时间、选重复方式、到点通知。"
               "M4 踩的坑是 Android 12+ 的精确闹钟和 13+ 的通知权限，都做了权限申请与说明；"
               "M9 在模拟器拨时钟测试时抓到一个双推进竞态——改系统时间的补偿和过期闹钟各推一步，"
               "一次跳掉一整天，靠 advanceRepeat 幂等判断修掉。这一页要讲清：提醒是真能响、能重复、能回跳的。")


def ai_page(d: Deck) -> None:
    s = d.slide(WHITE)
    header(d, s, "04 新功能 ②", "AI 摘要与待办：把大模型做成可选件")
    rows = [
        ("链路", "编辑页菜单 → AiSettings → AiClient（OpenAI 兼容）→ AiResultParser。"),
        ("容错解析", "截取首个 { 到最后一个 } 并严格校验；\n摘要 ≤200 字、待办 ≤5 条去重。"),
        ("离线兜底", "未配置 / 超时 / 断网 → LocalNoteAnalyzer 规则提取并标注。"),
        ("安全可控", "Key 只存本机不入库；结果先预览，确认后才写入正文。"),
        ("工程化", "解析与离线是纯 Java 类，16 条单测覆盖格式与边界。"),
    ]
    y = 2.12
    for i, (head, body) in enumerate(rows, 1):
        row(d, s, X0, y, 4.35, f"{i:02d}", head, body, num_size=16,
            head_size=12, body_size=9.8, body_h=0.5)
        if i < len(rows):
            d.line(s, X0, y + 0.82, 5.13, y + 0.82, color=HAIRLINE, width=0.75)
        y += 0.85
    d.text(s, X0, 6.35, 4.3, 0.3, "配置了用真实接口，没配置也能离线分析。",
           size=11, color=BLUE, font=SERIF)
    phone(d, s, "raw_shot_ai.png", 5.35, 1.95, 2.0,
          caption="① 分析结果：摘要 + 待办")
    phone(d, s, "raw_shot_ai_inserted.png", 7.83, 1.95, 2.0,
          caption="② 写入正文：摘要与待办清单")
    phone(d, s, "raw_shot_ai_offline.png", 10.31, 1.95, 2.0,
          caption="③ 离线兜底：规则分析并明确标注")
    footer(d, s)
    d.notes(s, "这是新功能里最亮的一项：M6 AI 摘要与待办。三张图分别是在线分析结果、"
               "确认后写入正文、断网时的离线兜底。讲三个关键词：可选件——不配 Key 也能用离线规则；"
               "可控——先预览，点插入才落库；安全——Key 只存本机 SharedPreferences，"
               "建库、日志、备份 JSON 都扫过没有泄露。解析器做了容错与上限，16 条单测覆盖。")


def experience_page(d: Deck) -> None:
    s = d.slide(WHITE)
    header(d, s, "04 新功能 ③", "可恢复删除与体验增强")
    blocks = [
        ("M5 回收站",
         "删除改为软删除：恢复、彻底删除（二次确认）、清空；\n"
         "删除文件夹按层级进回收站，恢复回原位置。"),
        ("M7 深色模式",
         "跟随系统 / 浅色 / 深色三态；只改窗口与控件，\n"
         "便签纸始终浅色——纸张质感是产品特征。"),
        ("M8 便签置顶",
         "多选批量置顶 / 取消，置顶排在列表最前；\n状态只存本机，不进 JSON 备份。"),
    ]
    y = 1.9
    for head, body in blocks:
        d.text(s, X0, y, 4.35, 0.3, head, size=13, bold=True, color=INK, font=SANS)
        d.text(s, X0, y + 0.34, 4.3, 0.78, body, size=10, color=MUTED,
               font=SANS, line_spacing=1.3)
        y += 1.32
    d.text(s, X0, 5.95, 4.3, 0.8, "误删可找回，夜里不刺眼，\n重要的便签浮在最上面。",
           size=12, color=BLUE, font=SERIF, line_spacing=1.3)
    phone(d, s, "raw_shot_trash_actions.png", 5.35, 1.95, 2.0,
          caption="回收站：恢复 / 彻底删除 / 取消")
    phone(d, s, "raw_shot_dark.png", 7.83, 1.95, 2.0,
          caption="深色模式：切换后的主列表")
    phone(d, s, "raw_shot_pinned.png", 10.31, 1.95, 2.0,
          caption="置顶：图钉标记，排在最前")
    footer(d, s)
    d.notes(s, "这一页是三项体验新功能：M5 回收站把删除改成软删除，可恢复、彻底删除要二次确认，"
               "删文件夹按层级进回收站并恢复回原位置；M7 深色模式三态切换，但便签纸刻意保持浅色；"
               "M8 置顶支持多选批量操作，状态只存本机不进备份。三张图从左到右正好对应三项。")


def team_page(d: Deck) -> None:
    s = d.slide(WHITE)
    header(d, s, "04 新功能 ④ · 团队", "团队新功能：标签搜索 + 统计排序")
    d.text(s, X0, 1.9, 3.95, 0.32, "刘嘉 · 标签系统 + 站内搜索", size=13.5,
           bold=True, color=INK, font=SANS)
    d.text(s, X0, 2.28, 3.9, 0.56,
           "给便签打标签、按标签筛选；\n关键词全局搜索按相关度排序，带搜索历史。",
           size=10, color=MUTED, font=SANS, line_spacing=1.25)
    d.text(s, X0, 2.88, 3.9, 0.26, "+1,180 / −10 行 · 5 个新类 · 29 条单测",
           size=10.2, color=BLUE, font=SANS)
    d.text(s, X0, 3.55, 3.95, 0.32, "罗奕峰 · 正文统计 + 列表排序", size=13.5,
           bold=True, color=INK, font=SANS)
    d.text(s, X0, 3.93, 3.9, 0.56,
           "编辑页一键统计字符与行数；列表按编辑 / 创建时间四向排序。",
           size=10, color=MUTED, font=SANS, line_spacing=1.25)
    d.text(s, X0, 4.53, 3.9, 0.26, "+153 / −6 行 · 2 个新类 · 9 条单测",
           size=10.2, color=BLUE, font=SANS)
    d.text(s, X0, 5.25, 3.9, 0.8,
           "两位成员的功能都按原分层扩展并已合并 develop：\n"
           "新增 7 个类、+1,333 / −16 行、38 条单测。",
           size=10, color=MUTED, font=SANS, line_spacing=1.3)
    d.text(s, X0, 6.2, 3.9, 0.6, "两个独立功能，\n同一套分层与单测标准。",
           size=11.5, color=BLUE, font=SERIF, line_spacing=1.3)
    phones = [
        ("raw_shot_tags.png", "标签编辑与筛选"),
        ("raw_shot_search.png", "站内搜索与历史"),
        ("raw_shot_sort.png", "列表四向排序"),
        ("raw_shot_stats.png", "正文统计"),
    ]
    x = 4.86
    for shot, caption in phones:
        phone(d, s, shot, x, 1.95, 1.65, caption=caption)
        x += 1.95
    d.text(s, 4.86, 6.08, 7.68, 0.5,
           "38 条单测：TagSql 6 · TagNames 8 · NoteSearchSql 8 · SearchHistory 7 · "
           "NoteListSort 3 · NoteTextStatistics 6",
           size=10, color=MUTED, font=SANS, line_spacing=1.3)
    footer(d, s)
    d.notes(s, "最后一项新功能来自两位组员：刘嘉的标签系统与站内搜索——5 个新类、"
               "+1,180 行、29 条单测；罗奕峰的正文统计与列表排序——2 个新类、+153 行、9 条单测。"
               "四张图分别对应标签编辑、搜索与历史、四向排序、正文统计。两个功能都按原分层扩展，"
               "已合并 develop，合计 7 个新类、38 条单测。")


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
    d.text(s, X0 + 0.24, 3.72, 2.6, 0.3, "验证证据", size=10.5,
           bold=True, color=BLUE, font=SANS)
    d.text(s, X0 + 0.24, 4.04, 11.2, 0.3,
           "78 条单测全部通过 · Android 17 模拟器实测 · Sonar / Lint 前后对比 · tools 脚本可复算",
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
           "develop 领先 master 30+ 个提交；报告、UML、扫描原始数据随交付包提供。",
           size=10, color=MUTED, font=SANS, line_spacing=1.35)
    d.text(s, X0, 6.38, 8.0, 0.4, "谢谢，请老师提问", size=15, color=BLUE,
           font=SERIF)
    footer(d, s)
    d.notes(s, "五个数字按顺序快速报完：78 条单测、注释密度 5.1% 到 20.8%、Sonar 漏洞 51 到 40、"
               "安全评级 D 到 C、重复率 2.9% 到 2.1%；口径都在 tools 脚本和 Sonar 原始 JSON 里。"
               "然后讲团队分工与局限——局限主动说出来，比被问到好。"
               "最后翻回新功能四页留给提问。")


def build(out: Path) -> Path:
    d = Deck(title="小米便签开源软件维护", footer_text=FOOTER)
    cover(d)
    arch_page(d)
    annotation_page(d)
    fix_page(d)
    reminder_page(d)
    ai_page(d)
    experience_page(d)
    team_page(d)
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
