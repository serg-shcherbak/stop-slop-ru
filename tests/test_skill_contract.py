from __future__ import annotations

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
CASES = ROOT / "eval" / "cases.md"
README = ROOT / "README.md"
OPENAI_METADATA = ROOT / "agents" / "openai.yaml"
REQUIRED_MODES = (
    "Полная редактура",
    "Написание с нуля",
    "Аудит",
    "Точечная редактура",
)
REQUIRED_GENRES = (
    "Отчет руководству",
    "Пост в соцсети",
    "Деловое письмо",
    "Статья/лонгрид",
    "Новость",
    "Email-рассылка",
)
REQUIRED_CASE_FIELDS = (
    "**Mode:**",
    "**Genre:**",
    "**Input:**",
    "**Protected facts:**",
    "**Expected invariants:**",
    "**Forbidden outcomes:**",
    "**Baseline observation:**",
)


class SkillContractTests(unittest.TestCase):
    def setUp(self) -> None:
        self.skill = SKILL.read_text(encoding="utf-8")

    def test_core_stays_within_word_budget(self) -> None:
        self.assertLessEqual(len(re.findall(r"\S+", self.skill)), 1300)

    def test_mode_contract_is_present(self) -> None:
        self.assertIn("## Режимы работы", self.skill)
        for mode in REQUIRED_MODES:
            self.assertIn(mode, self.skill)

    def test_reference_routing_is_conditional(self) -> None:
        references = self.skill.split("## Референсы", maxsplit=1)[1].split(
            "## Процедура", maxsplit=1
        )[0]
        for relative_path in (
            "references/phrases.md",
            "references/structures.md",
            "references/examples.md",
            "references/research.md",
        ):
            self.assertIn(relative_path, references)
        self.assertIn("точечной редактуре", references)
        self.assertIn("При аудите скилла", references)

    def test_voice_and_edit_boundaries_are_explicit(self) -> None:
        self.assertIn("3–5", self.skill)
        self.assertIn("не менять остальное", self.skill)
        self.assertNotIn('"Вы-подход"', self.skill)
        self.assertNotIn('"Мы-подход"', self.skill)

    def test_genre_table_has_the_six_approved_profiles(self) -> None:
        for genre in REQUIRED_GENRES:
            self.assertIn(genre, self.skill)

    def test_non_detector_contract_survives(self) -> None:
        self.assertIn("Не доказывай, что текст написал ИИ", self.skill)
        self.assertNotRegex(self.skill, r"(?i)(вероятност[ьи].{0,40}ИИ|гарантир.{0,40}детектор)")

    def test_cases_are_complete_and_cover_modes_and_genres(self) -> None:
        self.assertTrue(CASES.is_file(), "eval/cases.md is missing")
        cases = CASES.read_text(encoding="utf-8")
        case_ids = re.findall(r"^### Case (C\d+)\b", cases, flags=re.MULTILINE)
        self.assertGreaterEqual(len(case_ids), 8)
        self.assertEqual(len(case_ids), len(set(case_ids)))
        for field in REQUIRED_CASE_FIELDS:
            self.assertIn(field, cases)
        for mode in REQUIRED_MODES:
            self.assertIn(mode, cases)
        for genre in REQUIRED_GENRES:
            self.assertIn(genre, cases)

    def test_readme_documents_all_installation_routes(self) -> None:
        readme = README.read_text(encoding="utf-8")
        for agent in ("Codex", "Claude Code", "Gemini CLI", "Cursor", "OpenCode"):
            self.assertIn(agent, readme)
        for heading in (
            "Прямая установка",
            "Один клон и симлинки",
            "Установка агентом по ссылке",
        ):
            self.assertIn(heading, readme)
        self.assertIn("references/", readme)
        self.assertIn("eval/cases.md", readme)
        self.assertIn("https://github.com/serg-shcherbak/stop-slop-ru.git", readme)
        self.assertIn("mkdir -p ~/.agents/skills", readme)
        self.assertIn("mkdir -p ~/.claude/skills", readme)

    def test_codex_metadata_defaults_to_full_editing(self) -> None:
        metadata = OPENAI_METADATA.read_text(encoding="utf-8")
        self.assertIn("полную редактуру", metadata)


if __name__ == "__main__":
    unittest.main()
