from typing import Dict, List
from pytest import raises
from src.calculators.calculator4 import Calculator4


class MockRequest:
    def __init__(self, body: Dict):
        self.json = body




def test_media_happy():
    mock_request = MockRequest({"numbers": [10, 20, 30]})
    calc = Calculator4()

    result = calc.calculate(mock_request)

    assert result["data"]["calculator"] == 4
    assert result["data"]["success"] is True
    assert result["data"]["result"] == 20 #média


def test_body_mal_formatado():

    mock_request = MockRequest({'nums':[10, 20]})
    calc = Calculator4()


    with raises(Exception) as excinfo:
        calc.calculate(mock_request)

    assert "Body mal-formatado" in str(excinfo.value)
    