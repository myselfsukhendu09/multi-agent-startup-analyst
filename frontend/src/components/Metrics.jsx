export default function Metrics({ metrics }) {
  if (!metrics) return null;
  return (
    <div>
      <div className="metrics-row">
        <div className="metric">
          <div className="metric-value">{Math.round(metrics.agreement_rate * 100)}%</div>
          <div className="metric-label">Agreement</div>
        </div>
        <div className="metric">
          <div className="metric-value">{metrics.conflict_count}</div>
          <div className="metric-label">Conflicts</div>
        </div>
        <div className="metric">
          <div className="metric-value">{metrics.message_count}</div>
          <div className="metric-label">Messages</div>
        </div>
      </div>
      <div className="report-section" style={{ marginTop: 16 }}>
        <h3>Agent Influence</h3>
        <pre>{JSON.stringify(metrics.agent_influence, null, 2)}</pre>
      </div>
      <div className="report-section">
        <h3>Consensus Score</h3>
        <div className="metric-value">{Math.round(metrics.consensus_score * 100)}%</div>
      </div>
    </div>
  );
}
