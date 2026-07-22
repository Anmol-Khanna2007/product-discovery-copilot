export function ThemeCards({ themes }) {
  return (
    <section aria-labelledby="themes-heading">
      <div className="section-heading">
        <div>
          <p className="step-label">03 · Prioritize</p>
          <h2 id="themes-heading">MVP opportunity map</h2>
        </div>
        <span>Ranked by average priority</span>
      </div>
      <div className="theme-grid">
        {themes.map((theme, index) => (
          <article className="theme-card" key={theme.theme}>
            <div className="theme-card-heading">
              <span className="rank">{String(index + 1).padStart(2, "0")}</span>
              <span className="score">{theme.average_priority}</span>
            </div>
            <h3>{theme.theme}</h3>
            <p>{theme.recommendation}</p>
            <span className="item-count">{theme.item_count} feedback items</span>
          </article>
        ))}
      </div>
    </section>
  );
}

