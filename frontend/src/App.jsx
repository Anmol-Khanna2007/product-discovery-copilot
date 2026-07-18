import { useState } from "react";

const SAMPLE_FEEDBACK = `The dashboard crashes whenever I upload a large report.
I would love a calendar integration for due dates.
Keyboard focus disappears inside the settings window.
Reports are slow when the entire team signs in.
The first-time tutorial was easy and helpful.`;

export default function App() {
  const [feedback, setFeedback] = useState(SAMPLE_FEEDBACK);

  return (
    <div className="app-shell">
      <header className="site-header">
        <a className="brand" href="/" aria-label="Product Discovery Copilot home">
          <span className="brand-mark" aria-hidden="true">P</span>
          <span>Product Discovery Copilot</span>
        </a>
        <span className="environment-badge">Local AI baseline</span>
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

        <section className="panel input-panel" aria-labelledby="feedback-heading">
          <div>
            <p className="step-label">01 · Collect</p>
            <h2 id="feedback-heading">Feedback workspace</h2>
          </div>
          <label htmlFor="feedback">Enter one feedback statement per line</label>
          <textarea
            id="feedback"
            value={feedback}
            onChange={(event) => setFeedback(event.target.value)}
            rows="11"
          />
          <div className="form-footer">
            <span>{feedback.split("\n").filter(Boolean).length} statements ready</span>
            <button type="button">Analyze feedback</button>
          </div>
        </section>

        <section className="panel empty-panel" aria-live="polite">
          <p className="step-label">02 · Decide</p>
          <h2>Insight dashboard</h2>
          <div className="empty-state">
            <span aria-hidden="true">↗</span>
            <p>Run an analysis to see ranked themes and recommendations.</p>
          </div>
        </section>
      </main>
    </div>
  );
}

