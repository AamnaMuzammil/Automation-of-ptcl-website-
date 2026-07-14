import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import PTCL_TestPage  # noqa: E402

if __name__ == "__main__":
    unittest.main(module=PTCL_TestPage)
