import React from 'react';
import { PersonaSelector } from './PersonaSelector';
import { UploadDropzone } from './UploadDropzone';

export function LandingPage() {
  return (
    <main style={{ maxWidth: 760, margin: '0 auto', padding: '4rem 1rem' }}>
      <h1>Compare your beat to a producer</h1>
      <div style={{ marginTop: '2rem' }}>
        <UploadDropzone />
      </div>
      <div style={{ marginTop: '1rem' }}>
        <PersonaSelector />
      </div>
      <div style={{ marginTop: '1.5rem' }}>
        <button type="button">Analyze track</button>
      </div>
      <p style={{ marginTop: '1rem', fontSize: 14, color: '#4b5563' }}>
        We only compare extracted musical features; raw audio is not retained
      </p>
    </main>
  );
}
