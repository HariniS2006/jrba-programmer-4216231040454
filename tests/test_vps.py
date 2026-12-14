import pytest

import algorithms
import billing
import models
import vps
from billing import add_line, invoice_total


def test_binary_search_finds_item():
    assert algorithms.binary_search([3, 8, 15, 21], 15) == 2


def test_standard_parcel_charge():
    p = models.make_parcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard")
    assert p.charge() == 100


def test_round_up_kg_rounds_up():
    assert billing.round_up_kg(2.3) == 3


def test_summary_command(capsys):
    assert vps.main(["summary", "data/bookings.csv"]) == 0
    assert "Valid bookings: 11" in capsys.readouterr().out

# ---- my own tests below ----
def test_round_up_kg_heavier_parcel():
    assert billing.round_up_kg(7.2) == 8
def test_discount_starts_at_5000():
    assert billing.discount_percent(5000) == 5
def test_chargeable_weight_uses_higher():
    assert billing.chargeable_weight(2, 40, 30, 20) == 5
def test_parse_amount_with_comma():
    assert billing.parse_amount("Rs 1,250") == 1250
def test_add_line_starts_new_list():
    billing.add_line("Parcel VPS1001", 100)
    lines = billing.add_line("Parcel VPS1002", 90)
    assert len(lines) == 1
def test_invoice_total_counts_every_line():
    result = billing.invoice_total([{"amount": 3000}, {"amount": 2500}])
    assert result["subtotal"] == 5500
def test_hub_total_and_length():
    hub = models.Hub("Trichy")

    hub.add(models.make_parcel("VPS1001", "A", "Madurai", 2.5, "standard"))
    hub.add(models.make_parcel("VPS1002", "B", "Thanjavur", 0.8, "express"))
    hub.add(models.make_parcel("VPS1003", "C", "Karur", 12, "fragile"))

    assert len(hub) == 3
    assert hub.total_revenue() == 495
def test_merge_sort_returns_new_list():
    items = [42, 7, 19]
    assert algorithms.merge_sort(items) == [7, 19, 42]
    assert items == [42, 7, 19]
def test_find_duplicates():
    assert algorithms.find_duplicates(["B", "A", "B", "A", "C"]) == ["A", "B"]


def test_top_k_zero_is_empty():
    assert algorithms.top_k_heaviest([("VPS1001", 2.5)], 0) == []
def test_unknown_town_raises():
    graph = algorithms.build_graph([("Karur", "Namakkal", 45)])
    with pytest.raises(ValueError):
        algorithms.shortest_route(graph, "Trichy", "Karur")
def test_export_creates_file(tmp_path):
    output = tmp_path / "out" / "report.json"
    assert vps.main(["export", "data/bookings.csv", str(output)]) == 0
    assert output.exists()
def test_add_line_output_works_with_invoice_total():
    lines = add_line("Laptop", 50000)

    result = invoice_total(lines)

    assert result["subtotal"] == 50000