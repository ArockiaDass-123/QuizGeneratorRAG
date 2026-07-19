import React, { useState } from 'react';
import { CheckCircle2, XCircle } from 'lucide-react';

export default function QuizCard({ questionData, index }) {
  const [selectedOption, setSelectedOption] = useState(null);
  
  const { question, options, correct_answer, explanation } = questionData;
  const isAnswered = selectedOption !== null;

  const getOptionClass = (key) => {
    if (!isAnswered) {
      return "bg-slate-700 hover:bg-slate-600 border-slate-600";
    }
    if (key === correct_answer) {
      return "bg-emerald-900/50 border-emerald-500 text-emerald-100";
    }
    if (key === selectedOption && key !== correct_answer) {
      return "bg-red-900/50 border-red-500 text-red-100";
    }
    return "bg-slate-800 border-slate-700 opacity-50";
  };

  return (
    <div className="bg-slate-800 rounded-xl p-6 shadow-lg border border-slate-700 mb-6">
      <h3 className="text-xl font-semibold mb-4">
        <span className="text-blue-400 mr-2">Q{index + 1}.</span>
        {question}
      </h3>
      
      <div className="flex flex-col gap-3">
        {Object.entries(options).map(([key, value]) => (
          <button
            key={key}
            disabled={isAnswered}
            onClick={() => setSelectedOption(key)}
            className={`text-left p-4 rounded-lg border transition-all flex items-center justify-between
              ${getOptionClass(key)}
            `}
          >
            <span className="font-medium">
              <span className="mr-3 text-slate-400">{key}.</span> 
              {value}
            </span>
            {isAnswered && key === correct_answer && <CheckCircle2 className="text-emerald-500 w-5 h-5" />}
            {isAnswered && key === selectedOption && key !== correct_answer && <XCircle className="text-red-500 w-5 h-5" />}
          </button>
        ))}
      </div>

      {isAnswered && (
        <div className={`mt-5 p-4 rounded-lg ${selectedOption === correct_answer ? 'bg-emerald-900/20' : 'bg-red-900/20'} border ${selectedOption === correct_answer ? 'border-emerald-800' : 'border-red-800'}`}>
          <p className="font-bold mb-1 text-slate-200">
            {selectedOption === correct_answer ? '✅ Correct!' : `❌ Incorrect! The correct answer was ${correct_answer}.`}
          </p>
          <p className="text-slate-300 text-sm">
            <span className="font-semibold">Explanation: </span>
            {explanation}
          </p>
        </div>
      )}
    </div>
  );
}
