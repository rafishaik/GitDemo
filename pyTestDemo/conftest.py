import pytest


@pytest.fixture(scope="class")
def setup():
        print("i will be executed first")
        yield
        print("i will be executed again")

@pytest.fixture()
def dataLoad():
    print("data being created")
    return ["shaik", "rafi" , "rafi.com"]


@pytest.fixture(params=["Chrome", "Firefox", "Safari"])
def crossBrowser(request):
    return request.param
