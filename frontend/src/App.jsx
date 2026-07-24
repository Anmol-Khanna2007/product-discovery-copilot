import { useState } from "react";
import { FeedbackForm } from "./components/FeedbackForm";
import { InsightTable } from "./components/InsightTable";
import { MetricStrip } from "./components/MetricStrip";
import { StatusPanel } from "./components/StatusPanel";
import { ThemeCards } from "./components/ThemeCards";
import { useAnalysis } from "./hooks/useAnalysis";

const SAMPLE_FEEDBACK = `The dashboard crashes whenever I upload a large report.
I would love a calendar integration for due dates.
Keyboard focus disappears inside the settings window.
Reports are slow when the entire team signs in.
The first-time tutorial was easy and helpful.`;

function downloadResults(data) {
  const blob = new Blob([JSON.stringify(data, null, 2)], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = "product-insights.json";
  link.click();
  URL.revokeObjectURL(url);
}

export default function App() {
  const [feedback, setFeedback] = useState(SAMPLE_FEEDBACK);
  const { data, error, status, run } = useAnalysis();
  const loading = status === "loading";

  return (
    <div className="app-shell">
      <header className="site-header">
        <a className="brand" href="/" aria-label="Product Discovery Copilot home">
          <span className="brand-mark" aria-hidden="true">P</span>
          <span>Product Discovery Copilot</span>
        </a>
        <span className="environment-badge"><i aria-hidden="true" /> Local AI baseline</span>
      </header>

      <main id="main-content" className="page-grid">
        <section className="hero" aria-labelledby="page-title">
          <p className="eyebrow">AI product intelligence</p>
          <h1 id="page-title">Turn scattered feedback into an MVP decision.</h1>
          <p>
            Group recurring pain points, rank their urgency, and inspect every signal
            behind the recommendation.
          </p>
        </section>

        <div className="workspace-grid">
          <FeedbackForm
            value={feedback}
            onChange={setFeedback}
            onAnalyze={run}
            loading={loading}
          />
          {data && status === "success" ? (
            <section className="panel result-overview" aria-labelledby="overview-heading">
              <div className="result-heading">
                <div>
                  <p className="step-label">02 · Decide</p>
                  <h2 id="overview-heading">Insight dashboard</h2>
                </div>
                <button className="secondary-button" onClick={() => downloadResults(data)}>
                  Export JSON
                </button>
              </div>
              <MetricStrip data={data} />
              <div className="model-note">
                <span>Model {data.model_version}</span>
                <span>{data.latency_ms} ms</span>
                {data.duplicate_count > 0 && <span>{data.duplicate_count} duplicate removed</span>}
              </div>
            </section>
          ) : (
            <StatusPanel status={status} error={error} />
          )}
        </div>

        {data && status === "success" && (
          <div className="results" aria-live="polite">
            <ThemeCards themes={data.themes} />
            <InsightTable insights={data.insights} />
          </div>
        )}
      </main>

      <footer>
        <p>Explainable recommendations are decision support, not automatic product decisions.</p>
        <a href="http://localhost:8000/docs">API documentation</a>
      </footer>
    </div>
  );
}

