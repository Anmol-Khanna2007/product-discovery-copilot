export function StatusPanel({ status, error }) {
  if (status === "loading") {
    return (
      <section className="panel status-panel" aria-live="polite" aria-busy="true">
        <span className="loader" aria-hidden="true" />
        <div><h2>Finding repeated signals</h2><p>The service is ranking themes and building explanations.</p></div>
      </section>
    );
  }
  if (status === "error") {
    return (
      <section className="panel status-panel error-panel" role="alert">
        <span aria-hidden="true">!</span>
        <div><h2>Analysis could not finish</h2><p>{error}</p></div>
      </section>
    );
  }
  return (
    <section className="panel empty-panel" aria-live="polite">
      <p className="step-label">02 · Decide</p>
      <h2>Insight dashboard</h2>
      <div className="empty-state"><span aria-hidden="true">↗</span><p>Run an analysis to see ranked themes and recommendations.</p></div>
    </section>
  );
}

