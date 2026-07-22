export function MetricStrip({ data }) {
  const highPriority = data.insights.filter((item) => item.priority_score >= 65).length;
  const averageConfidence = data.insights.length
    ? Math.round(
        (data.insights.reduce((sum, item) => sum + item.confidence, 0) /
          data.insights.length) *
          100,
      )
    : 0;
  const metrics = [
    ["Processed", data.processed_count],
    ["Themes", data.themes.length],
    ["High priority", highPriority],
    ["Avg. confidence", `${averageConfidence}%`],
  ];

  return (
    <dl className="metric-strip">
      {metrics.map(([label, value]) => (
        <div key={label}>
          <dt>{label}</dt>
          <dd>{value}</dd>
        </div>
      ))}
    </dl>
  );
}

