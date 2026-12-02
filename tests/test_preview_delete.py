import ast
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock
import unittest


class PreviewDeleteTests(unittest.TestCase):
    def run_case(self, index, count, remove=True):
        tree=ast.parse((Path(__file__).resolve().parents[1]/'plugins/gallery_view_helpers.py').read_text())
        method=next(n for n in ast.walk(tree) if isinstance(n,ast.FunctionDef) and n.name=='_delete_in_preview')
        namespace={}
        exec(compile(ast.Module(body=[method],type_ignores=[]),'preview','exec'),namespace)
        app=SimpleNamespace(image_files=list(range(count)),_preview_index=index,_update_preview=Mock(),
                            widget_exists=lambda w:True,_preview_win=Mock())
        for name in ('_preview_img_lbl','_preview_counter','_preview_fname','_preview_info','_preview_rot_lbl'):
            setattr(app,name,Mock())
        app.delete_selected=lambda event: app.image_files.pop(index) if remove else None
        self.assertEqual(namespace['_delete_in_preview'](app),'break')
        app._preview_win.destroy.assert_not_called()
        return app

    def test_middle_goes_to_previous(self):
        self.assertEqual(self.run_case(2,4)._preview_index,1)

    def test_first_stays_at_first(self):
        self.assertEqual(self.run_case(0,3)._preview_index,0)

    def test_cancel_does_not_navigate(self):
        self.assertEqual(self.run_case(2,4,False)._preview_index,2)

    def test_last_image_keeps_empty_dialog(self):
        app=self.run_case(0,1)
        app._preview_counter.configure.assert_called_with(text='0 / 0')
