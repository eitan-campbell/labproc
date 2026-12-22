import math

import pytest

from labproc import Dilute, Procedure


def test_dilute_matches_hand_calculation():
    exp = Procedure([Dilute("pipet_10mL_A", 10, "flask_100mL_A", 100)], 0.1)
    result = exp.run()

    pipet = 0.02 / math.sqrt(3) / 10
    flask = 0.08 / math.sqrt(3) / 100
    expected = 0.01 * math.sqrt(pipet**2 + flask**2)

    assert result.mean() == pytest.approx(0.01, rel=0.001)
    assert result.std() == pytest.approx(expected, rel=0.02)