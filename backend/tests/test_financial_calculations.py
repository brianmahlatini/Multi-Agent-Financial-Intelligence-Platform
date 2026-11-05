from app.services.financial_calculations import calculate_ratios, calculate_trends
from app.services.financial_data import build_demo_financial_statements


def test_calculates_ratios_and_trends() -> None:
    statements = build_demo_financial_statements("ACME", [2023, 2024, 2025])

    ratios = calculate_ratios(statements)
    trends = calculate_trends(statements)

    assert 2025 in ratios
    assert ratios[2025]["current_ratio"] > 1
    assert trends["revenue_cagr"] > 0
