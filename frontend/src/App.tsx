import React, { useState } from 'react';
import { LandingPage } from './components/LandingPage';
import { ResultsDashboard } from './components/ResultsDashboard';
import type { ComparisonResult, FeedbackItem } from './types';

const sampleResults: ComparisonResult[] = [
  {
    reference_track_id: 'track-1',
    title: 'Track A',
    similarity_score: 0.88,
    tier: 'tier_1',
    key_distance: 0.12,
    tempo_distance: 0.08,
    timbre_distance: 0.2,
  },
];

const sampleFeedback: FeedbackItem[] = [
  {
    category: 'timbre',
    feature: 'brightness',
    direction: 'too_bright',
    magnitude: 0.18,
    confidence: 0.82,
    explanation: 'Your upload is brighter than the closest producer matches in this tempo band.',
    suggested_change: 'Reduce top-end energy and add more low-mid warmth.',
  },
];

export default function App() {
  const [showResults, setShowResults] = useState(false);

  return (
    <>
      {!showResults ? (
        <LandingPage />
      ) : (
        <ResultsDashboard results={sampleResults} feedback={sampleFeedback} />
      )}

      <div style={{ textAlign: 'center', paddingBottom: '2rem' }}>
        <button type="button" onClick={() => setShowResults((prev) => !prev)}>
          {showResults ? 'Back to landing' : 'Preview results'}
        </button>
      </div>
    </>
  );
}
