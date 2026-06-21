#Any pytest file should start with "test_"
import pytest

@pytest.mark.xfail
def test_firstProgram():
    print("Hello World")

@pytest.mark.smoke
def test_second2():
    print("Goodbye")


def test_crossBrowser(crossBrowser):
    print(crossBrowser)

