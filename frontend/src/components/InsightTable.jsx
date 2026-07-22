function tone(value) {
  return value.toLowerCase().replaceAll(" ", "-");
}

export function InsightTable({ insights }) {
  return (
    <section className="panel table-panel" aria-labelledby="insights-heading">
      <div className="section-heading">
        <div>
          <p className="step-label">04 · Inspect</p>
          <h2 id="insights-heading">Explainable insights</h2>
        </div>
        <span>Highest priority first</span>
      </div>
      <div className="table-scroll">
        <table>
          <thead>
            <tr>
              <th scope="col">Feedback</th>
              <th scope="col">Theme</th>
              <th scope="col">Signal</th>
              <th scope="col">Priority</th>
            </tr>
          </thead>
          <tbody>
            {insights.map((insight) => (
              <tr key={insight.id}>
                <td>
                  <p className="feedback-copy">{insight.text}</p>
                  <p className="rationale">{insight.rationale}</p>
                </td>
                <td><span className="tag">{insight.theme}</span></td>
                <td>
                  <span className={`tag ${tone(insight.sentiment)}`}>{insight.sentiment}</span>
                  <span className={`tag ${tone(insight.urgency)}`}>{insight.urgency}</span>
                </td>
                <td>
                  <strong className="priority-value">{insight.priority_score}</strong>
                  <span className="confidence">{Math.round(insight.confidence * 100)}% confidence</span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}

