const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000/api";

export type AnalysisRequest = {
  ticker: string;
  company_name: string;
  years: number[];
  focus_areas: string[];
};

export type AnalysisResponse = {
  report_id: string;
  ticker: string;
  status: string;
  executive_summary: string;
  ratios: Record<string, Record<string, number>>;
  trends: {
    revenue_cagr: number;
    net_income_cagr: number;
    latest_revenue: number;
    latest_net_income: number;
    yearly_growth: Array<{ year: number; revenue_growth: number; net_income_growth: number }>;
  };
  risks: Array<{ severity: string; category: string; signal: string; recommendation: string }>;
  citations: Array<{ title: string; url: string; publisher: string; accessed_at: string }>;
};

export async function createAnalysis(payload: AnalysisRequest): Promise<AnalysisResponse> {
  const response = await fetch(`${API_BASE_URL}/analyses`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  if (!response.ok) {
    throw new Error(`Analysis failed with ${response.status}`);
  }

  return response.json();
}
