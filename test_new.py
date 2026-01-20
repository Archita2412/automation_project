from new import add,divide
import pytest

def test_add():
    assert add(2,3) == 5, "2+3 should be 5"
    assert add(-1,1) == 0, "-1+1 should be zero"
    assert add(0,0) == 0, "0+0 should be zero"

def test_divide():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)