import ast
from pathlib import Path
import unittest
from workspace_design import settings_columns, reveal_geometry

ROOT=Path(__file__).resolve().parents[1]


class LayoutPolishTests(unittest.TestCase):
    def test_form_breakpoint_preserves_readable_columns(self):
        self.assertEqual(settings_columns(700),1)
        self.assertEqual(settings_columns(1179),1)
        self.assertEqual(settings_columns(1400),2)

    def test_reveal_uses_height_and_bounds_width(self):
        self.assertEqual(reveal_geometry(1920,1080),(1760,984))
        self.assertEqual(reveal_geometry(800,600),(752,504))
        self.assertEqual(reveal_geometry(3840,2160),(1760,2064))

    def test_actions_reserved_before_log(self):
        tree=ast.parse((ROOT/'plugins/ui_controls.py').read_text())
        fn=next(n for n in ast.walk(tree) if isinstance(n,ast.FunctionDef) and n.name=='create_ui')
        text=ast.unparse(fn)
        self.assertLess(text.index('side=tk.BOTTOM'),text.index('self._build_log_section'))
        self.assertLess(text.index('self._build_progress_section'),text.index('self._build_log_section'))

    def test_grid_host_is_separate_from_bottom_buttons(self):
        text=(ROOT/'plugins/ui_settings.py').read_text()
        self.assertIn('self._mk_section(self.section_host,',text)
        self.assertIn('frame = tk.Frame(self.container, bg=bg)',text)
