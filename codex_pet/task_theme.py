from __future__ import annotations

import re
import unicodedata
from enum import StrEnum


class TaskTheme(StrEnum):
    SLIDES = "slides"
    LITERATURE = "literature"
    WRITING = "writing"
    DATA = "data"
    EXPERIMENT = "experiment"
    CODE = "code"
    FIGURES = "figures"
    SUBMISSION = "submission"
    PLANNING = "planning"
    BREAK = "break"
    GENERAL = "general"


# Deliverable-specific matches precede broad research keywords.
RULES = (
    (TaskTheme.SLIDES, r"(?<![a-z0-9])pptx?(?![a-z0-9])|powerpoint|幻灯片|演示文稿|slides? deck|组会.{0,8}(?:汇报|讲稿)|答辩.{0,8}(?:汇报|讲稿)"),
    (TaskTheme.FIGURES, r"画图|绘图|科研配图|图表美化|作图|可视化|流程图|(?<![a-z0-9])(?:plotting|ggplot2|matplotlib|visualization)(?![a-z0-9])"),
    (TaskTheme.SUBMISSION, r"审稿意见|回复审稿|投稿|期刊格式|修改稿|返修|\b(?:rebuttal|cover letter|peer review)\b"),
    (TaskTheme.DATA, r"数据分析|统计分析|显著性|回归|聚类|差异分析|清洗数据|\b(?:anova|regression|statistics|data analysis)\b"),
    (TaskTheme.LITERATURE, r"文献检索|查文献|找文献|文献综述|引文核对|参考文献|精读|读论文|文献筛选|\b(?:pubmed|zotero|literature review|systematic review)\b"),
    (TaskTheme.EXPERIMENT, r"实验设计|实验方案|实验记录|实验流程|显微镜|样本记录|对照组|\b(?:experimental design|lab notebook|microscope)\b"),
    (TaskTheme.WRITING, r"写论文|论文写作|润色|改写|写摘要|写引言|论文翻译|手稿|\b(?:manuscript|abstract draft|proofread)\b"),
    (TaskTheme.CODE, r"脚本|调试|报错|代码|复现|\b(?:debug|python|rscript|notebook|traceback)\b"),
    (TaskTheme.PLANNING, r"研究计划|课题计划|开题计划|周计划|时间表|排期|任务拆解|\b(?:roadmap|research plan|timeline)\b"),
    (TaskTheme.BREAK, r"^(?:我先|我们先|去|想)?\s*(?:喝(?:杯|一杯)?咖啡|休息一下|喝茶)|^\s*(?:coffee break|take a break)\b"),
)
PATTERNS = tuple((theme, re.compile(pattern)) for theme, pattern in RULES)


def classify_task(message: object) -> TaskTheme:
    if not isinstance(message, str):
        return TaskTheme.GENERAL
    normalized = unicodedata.normalize("NFKC", message[:12000]).casefold().strip()
    # Skip explicit PPT exclusions before testing competing deliverables.
    for theme, pattern in PATTERNS:
        for match in pattern.finditer(normalized):
            prefix = normalized[max(0, match.start() - 24):match.start()]
            if re.search(r"(?:不要|不用|不需要|不做|无需|\bno\b|don't|do not)[^，。！？,.;!?]{0,14}$", prefix):
                continue
            return theme
    return TaskTheme.GENERAL
