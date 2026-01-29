

import pytest


@pytest.mark.usefixtures("browserInstance")
class TestExample():
    def test_check_fixtures(self):
        print("Execution in method")