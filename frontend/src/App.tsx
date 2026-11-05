import { useMemo, useState } from "react";
import Plot from "react-plotly.js";
import { BarChart3, CheckCircle2, ClipboardCheck, Loader2, Search, ShieldAlert } from "lucide-react";
import { AnalysisResponse, createAnalysis } from "./lib/api";

const focusOptions = ["liquidity", "profitability", "leverage", "growth", "cash_flow"];

export function App() {
  const [ticker, setTicker] = useState("ACME");
  const [companyName, setCompanyName] = useState("Acme Holdings");
  const [years, setYears] = useState("2023,2024,2025");
  const [focusAreas, setFocusAreas] = useState<string[]>(["liquidity", "profitability", "leverage", "growth"]);
  const [analysis, setAnalysis] = useState<AnalysisResponse | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const ratioYears = useMemo(() => Object.keys(analysis?.ratios ?? {}).sort(), [analysis]);
  const netMargins = ratioYears.map((year) => (analysis?.ratios[year].net_margin ?? 0) * 100);
  const currentRatios = ratioYears.map((year) => analysis?.ratios[year].current_ratio ?? 0);

  async function runAnalysis() {
    setIsLoading(true);
    setError(null);
    try {
      const parsedYears = years
        .split(",")
        .map((year) => Number(year.trim()))
        .filter(Boolean);
      const response = await createAnalysis({
        ticker,
        company_name: companyName,
        years: parsedYears,
        focus_areas: focusAreas,
      });
      setAnalysis(response);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Unknown error");
    } finally {
      setIsLoading(false);
    }
  }

  function toggleFocus(option: string) {
    setFocusAreas((current) =>
      current.includes(option) ? current.filter((item) => item !== option) : [...current, option],
    );
  }

  return (
    <main className="app-shell">
      <section className="workspace">
        <aside className="control-panel">
          <div className="brand">
            <BarChart3 size={28} />
            <div>
              <h1>Financial Intelligence</h1>
              <span>Multi-agent analyst workspace</span>
            </div>
          </div>

          <label>
            Ticker
            <input value={ticker} onChange={(event) => setTicker(event.target.value.toUpperCase())} />
          </label>

          <label>
            Company name
            <input value={companyName} onChange={(event) => setCompanyName(event.target.value)} />
          </label>

          <label>
            Historical years
            <input value={years} onChange={(event) => setYears(event.target.value)} />
          </label>

          <div className="focus-grid" aria-label="Focus areas">
            {focusOptions.map((option) => (
              <button
                className={focusAreas.includes(option) ? "selected" : ""}
                key={option}
                type="button"
                onClick={() => toggleFocus(option)}
              >
                {option.replace("_", " ")}
              </button>
            ))}
          </div>

          <button className="primary-action" onClick={runAnalysis} disabled={isLoading}>
            {isLoading ? <Loader2 className="spin" size={18} /> : <Search size={18} />}
            Run agent analysis
          </button>

          {error ? <p className="error">{error}</p> : null}
        </aside>

        <section className="results-panel">
          <div className="topline">
            <div>
              <span className="eyebrow">Report status</span>
              <h2>{analysis ? `${analysis.ticker} executive draft` : "Ready for analysis"}</h2>
            </div>
            <div className="status-pill">
              <ClipboardCheck size={18} />
              {analysis?.status ?? "pending input"}
            </div>
          </div>

          <div className="summary-band">
            <p>{analysis?.executive_summary ?? "Submit a company to generate a cited, approval-gated financial report."}</p>
          </div>

          <div className="metric-grid">
            <Metric label="Revenue CAGR" value={analysis ? `${(analysis.trends.revenue_cagr * 100).toFixed(1)}%` : "-"} />
            <Metric label="Net income CAGR" value={analysis ? `${(analysis.trends.net_income_cagr * 100).toFixed(1)}%` : "-"} />
            <Metric label="Latest revenue" value={analysis ? compactMoney(analysis.trends.latest_revenue) : "-"} />
            <Metric label="Latest net income" value={analysis ? compactMoney(analysis.trends.latest_net_income) : "-"} />
          </div>

          <div className="chart-row">
            <div className="chart-surface">
              <h3>Margin and liquidity history</h3>
              <Plot
                data={[
                  { x: ratioYears, y: netMargins, type: "bar", name: "Net margin %" },
                  { x: ratioYears, y: currentRatios, type: "scatter", mode: "lines+markers", name: "Current ratio", yaxis: "y2" },
                ]}
                layout={{
                  autosize: true,
                  margin: { t: 16, r: 44, b: 40, l: 48 },
                  paper_bgcolor: "transparent",
                  plot_bgcolor: "transparent",
                  font: { color: "#263238" },
                  yaxis: { title: "Net margin %" },
                  yaxis2: { title: "Current ratio", overlaying: "y", side: "right" },
                  legend: { orientation: "h" },
                }}
                useResizeHandler
                style={{ width: "100%", height: "320px" }}
                config={{ displayModeBar: false, responsive: true }}
              />
            </div>

            <div className="risk-surface">
              <h3><ShieldAlert size={18} /> Risk review</h3>
              {(analysis?.risks ?? []).map((risk) => (
                <article key={`${risk.category}-${risk.signal}`} className="risk-item">
                  <span>{risk.severity}</span>
                  <strong>{risk.category}</strong>
                  <p>{risk.signal}</p>
                  <small>{risk.recommendation}</small>
                </article>
              ))}
              {!analysis ? <p className="muted">Risk agents will populate this queue after analysis.</p> : null}
            </div>
          </div>

          <div className="citation-surface">
            <h3><CheckCircle2 size={18} /> Source citations</h3>
            {(analysis?.citations ?? []).map((citation) => (
              <a href={citation.url} key={citation.url} target="_blank" rel="noreferrer">
                <strong>{citation.title}</strong>
                <span>{citation.publisher}</span>
              </a>
            ))}
            {!analysis ? <p className="muted">Citations attach to each generated report draft.</p> : null}
          </div>
        </section>
      </section>
    </main>
  );
}

function Metric({ label, value }: { label: string; value: string }) {
  return (
    <div className="metric">
      <span>{label}</span>
      <strong>{value}</strong>
    </div>
  );
}

function compactMoney(value: number) {
  return new Intl.NumberFormat("en-US", {
    style: "currency",
    currency: "USD",
    notation: "compact",
    maximumFractionDigits: 1,
  }).format(value);
}
