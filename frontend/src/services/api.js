import axios from 'axios';

const API_URL = 'http://localhost:8000';

export const generateQuiz = async (sport, difficulty) => {
  try {
    const response = await axios.post(`${API_URL}/generate`, {
      sport,
      difficulty,
    });
    return response.data;
  } catch (error) {
    console.error('Error generating quiz:', error);
    throw error;
  }
};
