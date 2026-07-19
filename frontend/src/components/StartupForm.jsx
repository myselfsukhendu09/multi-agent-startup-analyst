import { useState } from 'react';

const empty = {
  company_name: '',
  website_url: '',
  pitch_deck_url: '',
  company_profile: '',
  news_articles: '',
  stage: 'pre-seed',
};

export default function StartupForm({ onSubmit, loading }) {
  const [form, setForm] = useState(empty);

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit({
      ...form,
      news_articles: form.news_articles.split('\n').filter(Boolean),
    });
  };

  return (
    <form onSubmit={handleSubmit}>
      <label>Company name</label>
      <input name="company_name" value={form.company_name} onChange={handleChange} required />

      <label>Website URL</label>
      <input name="website_url" value={form.website_url} onChange={handleChange} />

      <label>Pitch deck URL</label>
      <input name="pitch_deck_url" value={form.pitch_deck_url} onChange={handleChange} />

      <label>Stage</label>
      <select name="stage" value={form.stage} onChange={handleChange}>
        <option value="pre-seed">Pre-seed</option>
        <option value="seed">Seed</option>
        <option value="series-a">Series A</option>
        <option value="series-b">Series B+</option>
      </select>

      <label>Company profile</label>
      <textarea
        name="company_profile"
        value={form.company_profile}
        onChange={handleChange}
        placeholder="What does the company do?"
      />

      <label>News articles (one per line)</label>
      <textarea
        name="news_articles"
        value={form.news_articles}
        onChange={handleChange}
        placeholder="Paste links or headlines"
      />

      <button type="submit" disabled={loading}>
        {loading ? 'Starting...' : 'Start Analysis'}
      </button>
    </form>
  );
}
