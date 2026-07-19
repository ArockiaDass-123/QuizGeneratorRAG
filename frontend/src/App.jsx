import React, { useState } from 'react';
import Navbar from './components/Navbar';
import SportSelector from './components/SportSelector';
import DifficultySelector from './components/DifficultySelector';
import GenerateButton from './components/GenerateButton';
import QuizCard from './components/QuizCard';
import { generateQuiz } from './services/api';

function App() {
  const [sport, setSport] = useState("");
  const [difficulty, setDifficulty] = useState("");
  const [loading, setLoading] = useState(false);
  const [quizData, setQuizData] = useState(null);
  const [error, setError] = useState(null);

  const handleGenerate = async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await generateQuiz(sport, difficulty);
      setQuizData(data);
    } catch (err) {
      setError("Failed to generate quiz. Please ensure the backend is running and try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-900 text-slate-100 font-sans">
      <Navbar />
      
      <main className="container mx-auto px-4 py-8 max-w-4xl">
        {/* Controls Section */}
        <div className="bg-slate-800 p-6 rounded-xl shadow-lg border border-slate-700 mb-8">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
            <SportSelector selected={sport} onChange={setSport} />
            <DifficultySelector selected={difficulty} onChange={setDifficulty} />
          </div>
          
          <div className="flex justify-center">
            <div className="w-full md:w-1/2">
              <GenerateButton 
                onClick={handleGenerate} 
                isLoading={loading} 
                disabled={!sport || !difficulty} 
                isRegenerate={!!quizData}
              />
            </div>
          </div>
        </div>

        {/* Error State */}
        {error && (
          <div className="bg-red-900/50 border border-red-500 text-red-200 p-4 rounded-lg mb-8 text-center">
            {error}
          </div>
        )}

        {/* Quiz Display Section */}
        {quizData && quizData.questions && (
          <div className="animate-in fade-in slide-in-from-bottom-4 duration-500">
            <div className="flex items-center justify-between mb-6">
              <h2 className="text-2xl font-bold text-slate-100">
                {quizData.sport} Quiz <span className="text-slate-400 text-lg">({quizData.difficulty})</span>
              </h2>
            </div>
            
            <div className="space-y-6">
              {quizData.questions.map((q, idx) => (
                <QuizCard key={idx} index={idx} questionData={q} />
              ))}
            </div>
          </div>
        )}
      </main>
    </div>
  );
}

export default App;
