import { parseStatements } from "../api/client";

export function FeedbackForm({ value, onChange, onAnalyze, loading }) {
  const items = parseStatements(value);

  function submit(event) {
    event.preventDefault();
    if (items.length) onAnalyze(items);
  }

  return (
    <form className="panel input-panel" onSubmit={submit} aria-labelledby="feedback-heading">
      <div>
        <p className="step-label">01 · Collect</p>
        <h2 id="feedback-heading">Feedback workspace</h2>
      </div>
      <label htmlFor="feedback">Enter one feedback statement per line</label>
      <textarea
        id="feedback"
        value={value}
        onChange={(event) => onChange(event.target.value)}
        rows="11"
        aria-describedby="feedback-help"
      />
      <div className="form-footer" id="feedback-help">
        <span>{items.length} statements ready</span>
        <button type="submit" disabled={!items.length || loading}>
          {loading ? "Analyzing…" : "Analyze feedback"}
        </button>
      </div>
    </form>
  );
}

