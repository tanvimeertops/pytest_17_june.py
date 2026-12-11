
import pytest

class Test_fixture_class:

        #scope="package"
        #scope="session"
        @pytest.fixture(scope="class", autouse=True)
        def before_class(self):
                print("before class is running")
                yield
                print("after class is running")

        @pytest.fixture(autouse=True)
        def before_method(self):
                print("before method is running")
                yield
                print("after method is running")
        def test_1(self):
                print("test_1 is running")
        @pytest.mark.skip()
        def test_2(self):
                print("test_2 is running")
        def test_3(self):
                print("test_3 is running")

        feature=False
        @pytest.mark.skipif(not feature, reason="feature is not available")
        def test_4(self):
                print("test_4 is running")

        @pytest.mark.smoke
        def test_5(self):
         print("this is smoke test")

        @pytest.mark.wih
        def test_6(self):
           print("this is regression test")