import pytest

from csv_report import revenue_from_csv


def test_csv_revenue(sample_csv):
    assert revenue_from_csv(sample_csv) == 35000


def test_csv_empty(tmp_path):
    csv_file = tmp_path / "empty.csv"
    csv_file.write_text("price,quantity\n", encoding="utf-8")

    assert revenue_from_csv(csv_file) == 0


def test_csv_file_not_found(tmp_path):
    csv_file = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        revenue_from_csv(csv_file)


def test_csv_invalid_number(tmp_path):
    csv_file = tmp_path / "error.csv"
    csv_file.write_text(
        "price,quantity\nabc,2\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError):
        revenue_from_csv(csv_file)
