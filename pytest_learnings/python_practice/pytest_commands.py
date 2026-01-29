import pytest

@pytest.mark.usefixtures("setup")
class TestExample:


    def test_practice_programe(self):
        print("I will execute in mid")

    def test_practice_programe_2(self, data_load):
        print("I will execute in programe 2 ", data_load)
