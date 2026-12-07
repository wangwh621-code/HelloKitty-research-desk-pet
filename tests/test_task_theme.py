from __future__ import annotations
import json
import unittest
from codex_pet.codex_monitor import CodexEventParser
from codex_pet.state_machine import EventKind, MonitorEvent, PetState, PetStateMachine
from codex_pet.task_theme import TaskTheme, classify_task


class ResearchThemeTests(unittest.TestCase):
    def test_priority_and_examples(self):
        examples = {
            "把这篇论文做成组会ＰＰＴ": TaskTheme.SLIDES,
            "不用做 PPT，先帮我查文献": TaskTheme.LITERATURE,
            "润色这段论文": TaskTheme.WRITING,
            "做统计分析和回归": TaskTheme.DATA,
            "设计对照组和实验流程": TaskTheme.EXPERIMENT,
            "请调试 Python 脚本": TaskTheme.CODE,
            "用 matplotlib 做科研配图": TaskTheme.FIGURES,
            "回复审稿意见": TaskTheme.SUBMISSION,
            "帮我做研究计划": TaskTheme.PLANNING,
            "我先喝杯咖啡": TaskTheme.BREAK,
            "你好": TaskTheme.GENERAL,
        }
        for sample, theme in examples.items():
            with self.subTest(sample=sample):
                self.assertIs(classify_task(sample), theme)

    def test_latest_active_theme_then_resume(self):
        machine = PetStateMachine()
        parser = CodexEventParser()
        for thread, prompt in (("a", "组会PPT"), ("b", "文献检索")):
            line = json.dumps({"type": "event_msg", "payload": {"type": "user_message", "message": prompt}})
            event, = parser.parse_line(line, thread)
            self.assertNotIn(prompt, repr(event))
            machine.handle(event)
            machine.handle(MonitorEvent(EventKind.TASK_STARTED, thread))
        self.assertIs(machine.theme, TaskTheme.LITERATURE)
        machine.handle(MonitorEvent(EventKind.APPROVAL_REQUESTED, "b", "approval"))
        self.assertIs(machine.state, PetState.PERMISSION)
        self.assertIsNone(machine.theme)
        machine.handle(MonitorEvent(EventKind.TASK_ABORTED, "b"))
        self.assertIs(machine.theme, TaskTheme.SLIDES)
        self.assertIsNone(CodexEventParser(False).parse_line(line, "b")[0].theme)
