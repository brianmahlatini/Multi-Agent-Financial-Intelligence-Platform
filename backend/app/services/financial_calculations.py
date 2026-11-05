import pandas as pd

from app.schemas.analysis import FinancialStatement


def _frame(statements: list[FinancialStatement]) -> pd.DataFrame:
    return pd.DataFrame([statement.model_dump() for statement in statements]).sort_values("year")


def calculate_ratios(statements: list[FinancialStatement]) -> dict[int, dict[str, float]]:
    df = _frame(statements)
    df["gross_margin"] = df["gross_profit"] / df["revenue"]
    df["operating_margin"] = df["operating_income"] / df["revenue"]
    df["net_margin"] = df["net_income"] / df["revenue"]
    df["return_on_assets"] = df["net_income"] / df["total_assets"]
    df["return_on_equity"] = df["net_income"] / df["shareholders_equity"]
    df["current_ratio"] = df["current_assets"] / df["current_liabilities"]
    df["debt_to_equity"] = df["total_liabilities"] / df["shareholders_equity"]
    df["free_cash_flow"] = df["operating_cash_flow"] - df["capital_expenditure"]
    df["free_cash_flow_margin"] = df["free_cash_flow"] / df["revenue"]

    ratio_columns = [
        "gross_margin",
        "operating_margin",
        "net_margin",
        "return_on_assets",
        "return_on_equity",
        "current_ratio",
        "debt_to_equity",
        "free_cash_flow_margin",
    ]
    return {
        int(row["year"]): {column: round(float(row[column]), 4) for column in ratio_columns}
        for _, row in df.iterrows()
    }


def calculate_trends(statements: list[FinancialStatement]) -> dict[str, float | list[dict[str, float]]]:
    df = _frame(statements)
    periods = max(len(df) - 1, 1)
    first = df.iloc[0]
    last = df.iloc[-1]

    revenue_cagr = (last["revenue"] / first["revenue"]) ** (1 / periods) - 1
    net_income_cagr = (last["net_income"] / first["net_income"]) ** (1 / periods) - 1

    df["revenue_growth"] = df["revenue"].pct_change().fillna(0)
    df["net_income_growth"] = df["net_income"].pct_change().fillna(0)

    return {
        "revenue_cagr": round(float(revenue_cagr), 4),
        "net_income_cagr": round(float(net_income_cagr), 4),
        "latest_revenue": round(float(last["revenue"]), 2),
        "latest_net_income": round(float(last["net_income"]), 2),
        "yearly_growth": [
            {
                "year": int(row["year"]),
                "revenue_growth": round(float(row["revenue_growth"]), 4),
                "net_income_growth": round(float(row["net_income_growth"]), 4),
            }
            for _, row in df.iterrows()
        ],
    }
