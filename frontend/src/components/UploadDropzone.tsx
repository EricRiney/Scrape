import React from 'react';

export function UploadDropzone() {
  return (
    <div style={{ border: '2px dashed #d1d5db', borderRadius: 12, padding: '2rem', textAlign: 'center' }}>
      <p>Drop your WAV or MP3 here</p>
      <button type="button">Choose file</button>
    </div>
  );
}
