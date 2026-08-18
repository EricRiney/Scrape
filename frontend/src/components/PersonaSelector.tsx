import React from 'react';

export function PersonaSelector() {
  return (
    <div style={{ display: 'none' }}>
      <label htmlFor="persona">Persona</label>
      <select id="persona" defaultValue="madlib">
        <option value="madlib">Madlib</option>
      </select>
    </div>
  );
}
