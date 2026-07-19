import React from 'react';

const SPORTS = [
  "Cricket", "Football", "Tennis", "Basketball", "Badminton",
  "Formula 1", "Volleyball", "Hockey", "Kabaddi", "Baseball"
];

export default function SportSelector({ selected, onChange }) {
  return (
    <div className="flex flex-col gap-2">
      <label className="text-sm font-medium text-slate-300">Select Sport</label>
      <select
        value={selected}
        onChange={(e) => onChange(e.target.value)}
        className="bg-slate-800 border border-slate-700 text-slate-100 rounded-lg p-3 outline-none focus:border-blue-500 transition-colors"
      >
        <option value="" disabled>Choose a sport</option>
        {SPORTS.map(sport => (
          <option key={sport} value={sport}>{sport}</option>
        ))}
      </select>
    </div>
  );
}
