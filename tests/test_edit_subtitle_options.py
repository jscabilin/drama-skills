import importlib.util
import io
import unittest
from contextlib import redirect_stderr
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills/short-drama-edit"
SPEC = importlib.util.spec_from_file_location("edit_subtitle_options", SKILL / "scripts/edit_tool.py")
assert SPEC and SPEC.loader
edit = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(edit)

TAGALOG = "Hindi mo ako kilala, pero kilala ko ang buong pamilya mo."


def style_fields(ass: str) -> list[str]:
    row = next(line for line in ass.splitlines() if line.startswith("Style:"))
    return row.split(":", 1)[1].split(",")


class SubtitleLineCharsTests(unittest.TestCase):
    def test_latin_limit_shortens_tagalog_lines_without_chopping_words(self):
        default = [cue.text for cue in edit._display_cues([(0.0, 4.0, TAGALOG, ())])]
        short = [
            cue.text
            for cue in edit._display_cues([(0.0, 4.0, TAGALOG, ())], latin_limit=24)
        ]
        self.assertGreater(len(short), len(default))
        self.assertTrue(all(len(piece) <= 24 for piece in short), short)
        self.assertEqual(" ".join(short).split(), " ".join(default).split())

    def test_latin_limit_leaves_cjk_lines_alone(self):
        line = "一二三四五六七八九十甲乙丙丁戊己庚辛"
        self.assertEqual(
            edit._split_display(line, latin_limit=20), edit._split_display(line)
        )

    def test_cues_still_share_the_line_window(self):
        cues = edit._display_cues([(2.0, 6.0, TAGALOG, ())], latin_limit=20)
        self.assertAlmostEqual(cues[0].start, 2.0)
        self.assertAlmostEqual(cues[-1].end, 6.0)
        for before, after in zip(cues, cues[1:]):
            self.assertAlmostEqual(before.end, after.start)


class SubtitleFontTests(unittest.TestCase):
    def test_font_goes_into_the_style_name_field(self):
        cue = edit.DisplayCue(0.0, 2.0, "Sige na. Ingat ka.")
        default = style_fields(edit._build_ass([cue], 1080, 1920))
        chosen = style_fields(edit._build_ass([cue], 1080, 1920, font="Montserrat ExtraBold"))
        self.assertEqual(chosen[1], "Montserrat ExtraBold")
        self.assertEqual(default[1], edit.SUBTITLE_FONT)
        # Only the font changes; size, colours and margins stay put.
        self.assertEqual(chosen[2:], default[2:])

    def test_screen_text_cards_use_the_same_font(self):
        ass = edit._build_screen_text_ass([], 1080, 1920, font="Poppins Bold")
        self.assertEqual(style_fields(ass)[1], "Poppins Bold")


class SubtitleOptionParsingTests(unittest.TestCase):
    def run_main(self, *extra: str) -> int:
        with redirect_stderr(io.StringIO()):
            try:
                return edit.main(["check", "/nonexistent-episode", *extra])
            except SystemExit as exit_:
                return int(exit_.code or 0)

    def test_font_names_that_would_break_the_style_line_are_refused(self):
        for bad in ("Arial,Bold", "Font{x}", "  ", "Two\nLines"):
            with self.subTest(bad=bad):
                self.assertEqual(self.run_main("--subtitle-font", bad), 2)

    def test_line_chars_outside_the_range_are_refused(self):
        low, high = edit.SUBTITLE_LINE_CHARS_RANGE
        for bad in (str(low - 1), str(high + 1), "0", "abc"):
            with self.subTest(bad=bad):
                self.assertEqual(self.run_main("--subtitle-line-chars", bad), 2)

    def test_valid_values_pass_parsing(self):
        self.assertEqual(edit._subtitle_font(" Montserrat ExtraBold "), "Montserrat ExtraBold")
        self.assertEqual(edit._subtitle_line_chars("30"), 30)


if __name__ == "__main__":
    unittest.main()
