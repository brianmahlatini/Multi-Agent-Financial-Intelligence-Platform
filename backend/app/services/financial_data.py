from app.schemas.analysis import FinancialStatement


def build_demo_financial_statements(ticker: str, years: list[int]) -> list[FinancialStatement]:
    """Create deterministic demo statements until live filing ingestion is connected."""
    base_revenue = 72_000_000_000 + (sum(ord(char) for char in ticker.upper()) % 12) * 1_000_000_000
    statements: list[FinancialStatement] = []

    for index, year in enumerate(sorted(years)):
        growth = 1 + (0.08 * index)
        revenue = base_revenue * growth
        gross_profit = revenue * (0.24 + min(index, 3) * 0.01)
        operating_income = revenue * (0.105 + min(index, 3) * 0.006)
        net_income = revenue * (0.085 + min(index, 3) * 0.005)
        total_assets = revenue * 1.45
        total_liabilities = total_assets * max(0.48 - index * 0.02, 0.36)
        shareholders_equity = total_assets - total_liabilities
        current_assets = revenue * 0.42
        current_liabilities = revenue * max(0.29 - index * 0.01, 0.23)
        operating_cash_flow = revenue * (0.12 + index * 0.004)
        capital_expenditure = revenue * (0.075 + index * 0.003)

        statements.append(
            FinancialStatement(
                year=year,
                revenue=round(revenue, 2),
                gross_profit=round(gross_profit, 2),
                operating_income=round(operating_income, 2),
                net_income=round(net_income, 2),
                total_assets=round(total_assets, 2),
                total_liabilities=round(total_liabilities, 2),
                shareholders_equity=round(shareholders_equity, 2),
                current_assets=round(current_assets, 2),
                current_liabilities=round(current_liabilities, 2),
                operating_cash_flow=round(operating_cash_flow, 2),
                capital_expenditure=round(capital_expenditure, 2),
            )
        )

    return statements
