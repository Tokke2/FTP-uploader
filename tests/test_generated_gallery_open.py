import ast
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock


class GeneratedGalleryOpenTests(unittest.TestCase):
    def test_opens_actual_folder_even_if_browser_fails(self):
        tree=ast.parse((Path(__file__).resolve().parents[1]/'plugins/ui_controls.py').read_text())
        method=next(n for n in ast.walk(tree) if isinstance(n,ast.FunctionDef) and n.name=='_open_generated_gallery')
        for browser_failure in (False,True):
            browser=Mock()
            if browser_failure: browser.open.side_effect=OSError('browser unavailable')
            namespace={'Path':Path,'webbrowser':browser}
            exec(compile(ast.Module(body=[method],type_ignores=[]),'open','exec'),namespace)
            app=SimpleNamespace(_open_in_os=Mock(),write_log=Mock())
            with tempfile.TemporaryDirectory() as folder:
                index=Path(folder)/'index.html';index.touch()
                namespace['_open_generated_gallery'](app,index)
                browser.open.assert_called_once_with(index.as_uri())
                app._open_in_os.assert_called_once_with(index.parent)
