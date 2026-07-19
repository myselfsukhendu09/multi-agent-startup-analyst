const API = import.meta.env.VITE_API_URL || 'http://localhost:8000';

async function request(path, options = {}) {
  const res = await fetch(`${API}${path}`, {
    ...options,
    headers: {
      'Content-Type': 'application/json',
      ...options.headers,
    },
  });
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}

export const createRun = (payload) => request('/runs', {
  method: 'POST',
  body: JSON.stringify(payload),
});

export const startRun = (runId) => request(`/runs/${runId}/start`, { method: 'POST' });

export const getRun = (runId) => request(`/runs/${runId}`);

export const listRuns = () => request('/runs');

export const submitReview = (runId, review) => request(`/runs/${runId}/review`, {
  method: 'POST',
  body: JSON.stringify(review),
});

export const getMetrics = (runId) => request(`/runs/${runId}/metrics`);
