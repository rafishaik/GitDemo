
import pytest

@pytest.mark.smoke
@pytest.mark.skip
def test_firstProgram11():
    msg = "Success! Thank you!"
    assert msg == "Success!" , "Test failed!"


def test_secondProgram22(setup):
    a = 4
    b = 6
    assert a + 2 == 6 , "addition did nothing"


