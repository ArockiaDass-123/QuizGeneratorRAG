import React from 'react';
import { Trophy } from 'lucide-react';

export default function Navbar() {
  return (
    <nav className="bg-slate-800 border-b border-slate-700 p-4">
      <div className="container mx-auto flex items-center gap-3">
        <Trophy className="text-yellow-500 w-8 h-8" />
        <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-400 to-emerald-400 bg-clip-text text-transparent">
          Sports Quiz AI
        </h1>
      </div>
    </nav>
  );
}
