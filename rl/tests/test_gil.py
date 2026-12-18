import os
import subprocess
import sys
import sysconfig
import unittest


class GILTests(unittest.TestCase):

    if sysconfig.get_config_var('Py_GIL_DISABLED'):

        def test_import_does_not_enable_gil(self):
            # rl/readline.c declares Py_MOD_GIL_NOT_USED on free-threaded
            # builds. Importing an extension without that declaration would
            # re-enable the GIL for the whole process.
            code = """\
import sys
assert not sys._is_gil_enabled()
import rl
assert not sys._is_gil_enabled()
"""
            env = {k: v for k, v in os.environ.items() if k != 'PYTHON_GIL'}
            result = subprocess.run(
                [sys.executable, '-c', code], env=env,
                capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)

