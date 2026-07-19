export default function AgentOutput({ agents }) {
  return (
    <div>
      {Object.entries(agents).map(([name, out]) => (
        <div key={name} className="report-section">
          <h3>{name.charAt(0).toUpperCase() + name.slice(1)} Agent</h3>
          {out.status === 'completed' ? (
            <pre>{JSON.stringify(out.output, null, 2)}</pre>
          ) : out.status === 'failed' ? (
            <pre style={{ color: 'var(--danger)' }}>{out.error || 'Failed'}</pre>
          ) : (
            <p style={{ color: 'var(--muted)' }}>Waiting...</p>
          )}
        </div>
      ))}
    </div>
  );
}
