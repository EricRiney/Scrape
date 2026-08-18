import React from 'react';
import type { ComparisonResult, FeedbackItem } from '../types';

type ResultsDashboardProps = {
  results: ComparisonResult[];
  feedback: FeedbackItem[];
};

export function ResultsDashboard({ results, feedback }: ResultsDashboardProps) {
  return (
    <main style={{ maxWidth: 960, margin: '0 auto', padding: '2rem 1rem' }}>
      <h2>Comparison results</h2>
      <div>
        {results.map((result) => (
          <div key={result.reference_track_id} style={{ border: '1px solid #e5e7eb', borderRadius: 12, padding: '1rem', marginBottom: '1rem' }}>
            <h3>{result.title}</h3>
            <p>Similarity: {result.similarity_score}</p>
            <p>Tier: {result.tier}</p>
          </div>
        ))}
      </div>

      <div style={{ marginTop: '2rem' }}>
        <h3>Feedback</h3>
        {feedback.map((item, index) => (
          <div key={`${item.feature}-${index}`} style={{ border: '1px solid #e5e7eb', borderRadius: 12, padding: '1rem', marginBottom: '1rem' }}>
            <p><strong>{item.feature}</strong> — {item.direction}</p>
            <p>{item.explanation}</p>
            <p>{item.suggested_change}</p>
          </div>
        ))}
      </div>
    </main>
  );
}
