export default function ReportView({ report }) {
  if (!report || Object.keys(report).length === 0) {
    return <p style={{ color: 'var(--muted)' }}>No report yet.</p>;
  }

  const rec = report.investment_recommendation?.recommendation?.toLowerCase() || 'watch';
  const recClass = rec.includes('invest') ? 'rec-invest' : rec.includes('pass') ? 'rec-pass' : 'rec-watch';

  return (
    <div>
      <div className={`recommendation ${recClass}`}>
        Recommendation: {report.investment_recommendation?.recommendation || 'Watch'}
      </div>

      <div className="report-section">
        <h3>Company Overview</h3>
        <pre>{JSON.stringify(report.company_overview, null, 2)}</pre>
      </div>

      <div className="report-section">
        <h3>Market Opportunity</h3>
        <pre>{JSON.stringify(report.market_opportunity, null, 2)}</pre>
      </div>

      <div className="report-section">
        <h3>Competitive Landscape</h3>
        <pre>{JSON.stringify(report.competitive_landscape, null, 2)}</pre>
      </div>

      <div className="report-section">
        <h3>Risks and Concerns</h3>
        <pre>{JSON.stringify(report.risks_and_concerns, null, 2)}</pre>
      </div>

      <div className="report-section">
        <h3>Financial Summary</h3>
        <pre>{JSON.stringify(report.financial_summary, null, 2)}</pre>
      </div>

      <div className="report-section">
        <h3>Rationale</h3>
        <p>{report.investment_recommendation?.rationale || ''}</p>
      </div>
    </div>
  );
}
