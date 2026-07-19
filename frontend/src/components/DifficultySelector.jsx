import React from 'react';

const DIFFICULTIES = ["Easy", "Medium", "Hard"];

export default function DifficultySelector({ selected, onChange }) {
  return (
    <div className="flex flex-col gap-2">
      <label className="text-sm font-medium text-slate-300">Difficulty</label>
      <select
        value={selected}
        onChange={(e) => onChange(e.target.value)}
        className="bg-slate-800 border border-slate-700 text-slate-100 rounded-lg p-3 outline-none focus:border-blue-500 transition-colors"
      >
        <option value="" disabled>Choose difficulty</option>
        {DIFFICULTIES.map(diff => (
          <option key={diff} value={diff}>{diff}</option>
        ))}
      </select>
    </div>
  );
}
