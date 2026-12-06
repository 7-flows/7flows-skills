import re
from pathlib import Path

from sevenflows import FLOWS


def test_flows_are_the_approved_seven_in_order() -> None:
    assert FLOWS == ("test", "sell", "earn", "gather", "choose", "make", "care")


def released(flows_md: str) -> list[str]:
    rows = re.findall(r"^\| (\w+) \| .+ \| (yes|not yet) \|$", flows_md, re.MULTILINE)
    return [flow for flow, state in rows if state == "yes"]


def test_test_and_sell_are_the_released_flows() -> None:
    flows_md = (Path(__file__).parent.parent / "method" / "flows.md").read_text()
    assert released(flows_md) == ["Test", "Sell"]
