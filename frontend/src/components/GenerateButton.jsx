import React from 'react';
import { Loader2, Zap } from 'lucide-react';

export default function GenerateButton({ onClick, isLoading, disabled, isRegenerate }) {
  return (
    <button
      onClick={onClick}
      disabled={disabled || isLoading}
      className={`flex items-center justify-center gap-2 w-full p-3 rounded-lg font-bold text-white transition-all
        ${disabled 
          ? 'bg-slate-700 cursor-not-allowed opacity-50' 
          : 'bg-blue-600 hover:bg-blue-500 active:scale-[0.98]'
        }
      `}
    >
      {isLoading ? (
        <>
          <Loader2 className="animate-spin w-5 h-5" />
          {isRegenerate ? 'Regenerating...' : 'Generating...'}
        </>
      ) : (
        <>
          <Zap className="w-5 h-5" />
          {isRegenerate ? 'Regenerate Quiz' : 'Generate Quiz'}
        </>
      )}
    </button>
  );
}
