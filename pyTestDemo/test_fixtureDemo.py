import pytest


@pytest.mark.usefixtures("setup")
class TestExample:

    def test_thirdProgram23(self):
        print("i will be execute steps in fixtureDemo method")

    def test_thirdProgram231(self):
        print("i will be execute steps in fixtureDemo1 method")

    def test_thirdProgram232(self):
        print("i will be execute steps in fixtureDemo2 method")

    def test_thirdProgram233(self):
        print("i will be execute steps in fixtureDemo3 method")

    def test_thirdProgram234(self):
        print("i will be execute steps in fixtureDemo4 method")