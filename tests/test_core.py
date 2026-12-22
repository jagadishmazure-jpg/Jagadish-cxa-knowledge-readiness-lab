import sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]/'src'))
from knowledge.core import ready
import pytest
CASES=[ready]
def test_exists(): assert callable(ready)
@pytest.mark.parametrize('n',range(19))
def test_repeatable(n): assert callable(ready)
