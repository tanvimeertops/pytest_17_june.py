
import pytest

class test_fixture_class:
    
    @pytest.fixture(scope="class", autouse=True)
    def before_class():
        print("before class is running")
        yield
        print("after class is running")

    @pytest.fixture(autouse=True)
    def before_method():
            print("before method is running")
            yield
            print("after method is running")
    def test_1():
            print("test_1 is running")
    def test_2():
            print("test_2 is running")
    def test_3():
            print("test_3 is running")