import { useEffect, useState } from 'react';
import * as api from './services/api';
import StartupForm from './components/StartupForm';
import WorkflowGraph from './components/WorkflowGraph';
import AgentOutput from './components/AgentOutput';
import ReportView from './components/ReportView';
import Metrics from './components/Metrics';

export default function App() {
  const [run, setRun] = useState(null);
  const [runs, setRuns] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [reviewNote, setReviewNote] = useState('');

  useEffect(() => {
    api.listRuns().then(setRuns).catch(() => {});
  }, [run?.state]);

  useEffect(() => {
    if (!run) return;
    const timer = setInterval(() => {
      api.getRun(run.run_id).then((r) => {
        setRun(r);
        if (r.state === 'completed') {
          clearInterval(timer);
        }
      });
    }, 1200);
    return () => clearInterval(timer);
  }, [run?.run_id]);

  const handleSubmit = async (payload) => {
    setLoading(true);
    setError('');
    try {
      const r = await api.createRun(payload);
      setRun(r);
      const started = await api.startRun(r.run_id);
      setRun(started);
      const all = await api.listRuns();
      setRuns(all);
    } catch (e) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  };

  const handleReview = async (approve) => {
    if (!run) return;
    try {
      const r = await api.submitReview(run.run_id, { approve, overrides: {}, notes: reviewNote });
      setRun(r);
      setReviewNote('');
    } catch (e) {
      setError(e.message);
    }
  };

  const loadRun = async (id) => {
    const r = await api.getRun(id);
    setRun(r);
  };

  const isPaused = run?.state === 'paused';
  const isCompleted = run?.state === 'completed';

  return (
    <div className="app">
      <header>
        <h1>Multi-Agent Startup Analyst</h1>
        <p>Research, market, financial, risk, and report agents working together.</p>
      </header>

      {error && <div className="card" style={{ border: '1px solid var(--danger)' }}>{error}</div>}

      <div className="grid">
        <div>
          <div className="card">
            <h2>New Analysis</h2>
            <StartupForm onSubmit={handleSubmit} loading={loading} />
          </div>

          <div className="card">
            <h2>Recent Runs</h2>
            {runs.length === 0 ? (
              <p style={{ color: 'var(--muted)' }}>No runs yet.</p>
            ) : (
              <ul style={{ listStyle: 'none', padding: 0, margin: 0 }}>
                {runs.map((r) => (
                  <li key={r.run_id} style={{ marginBottom: 10 }}>
                    <button className="secondary" onClick={() => loadRun(r.run_id)} style={{ width: '100%', textAlign: 'left' }}>
                      {r.payload.company_name || 'Untitled'} <span style={{ float: 'right', color: 'var(--muted)' }}>{r.state}</span>
                    </button>
                  </li>
                ))}
              </ul>
            )}
          </div>
        </div>

        <div>
          <div className="card">
            <h2>Workflow</h2>
            <WorkflowGraph agents={run?.agents || {}} currentRun={run} />
          </div>

          {isPaused && (
            <div className="card human-review">
              <h2>Human Review Required</h2>
              <p>The Research Agent has finished. Review its output, then approve or reject.</p>
              <textarea
                value={reviewNote}
                onChange={(e) => setReviewNote(e.target.value)}
                placeholder="Notes or overrides"
              />
              <div style={{ display: 'flex', gap: 10 }}>
                <button onClick={() => handleReview(true)}>Approve & Continue</button>
                <button className="secondary" onClick={() => handleReview(false)}>Reject & Restart</button>
              </div>
            </div>
          )}

          <div className="card">
            <h2>Agent Outputs</h2>
            <AgentOutput agents={run?.agents || {}} />
          </div>

          <div className="card">
            <h2>Investment Memo</h2>
            <ReportView report={run?.final_report} />
          </div>

          {isCompleted && run && (
            <div className="card">
              <h2>Collaboration Metrics</h2>
              <MetricsLoader runId={run.run_id} />
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

function MetricsLoader({ runId }) {
  const [metrics, setMetrics] = useState(null);
  useEffect(() => {
    api.getMetrics(runId).then(setMetrics).catch(() => {});
  }, [runId]);
  return <Metrics metrics={metrics} />;
}
