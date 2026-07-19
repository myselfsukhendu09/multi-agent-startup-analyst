const agentMeta = {
  research: { icon: '🔎', desc: 'Collects company data' },
  market: { icon: '📊', desc: 'Sizes market & trends' },
  financial: { icon: '💰', desc: 'Evaluates economics' },
  risk: { icon: '⚠️', desc: 'Scores risks' },
  report: { icon: '📄', desc: 'Writes investment memo' },
};

export default function WorkflowGraph({ agents, currentRun }) {
  const names = ['research', 'market', 'financial', 'risk', 'report'];
  const active = currentRun?.state === 'running' ? names.find(n => agents[n]?.status === 'running') : null;

  return (
    <div className="workflow">
      {names.map((name, idx) => {
        const out = agents[name] || { status: 'pending' };
        const meta = agentMeta[name];
        const isActive = active === name;
        return (
          <div key={name} className={`agent-node ${isActive ? 'active' : ''}`}>
            <div className="agent-icon">{meta.icon}</div>
            <div className="agent-info">
              <div className="agent-name">{name.charAt(0).toUpperCase() + name.slice(1)} Agent</div>
              <div className="agent-desc">{meta.desc}</div>
            </div>
            <span className={`status-pill status-${out.status}`}>{out.status}</span>
          </div>
        );
      })}
    </div>
  );
}
