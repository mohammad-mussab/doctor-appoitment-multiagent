import axios from 'axios';

const API_BASE_URL = 'http://127.0.0.1:8000';

// Create axios instance with default config
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 30000, // 30 seconds timeout
});

/**
 * Submit a query to the doctor appointment system
 * @param {string} messages - The user's query
 * @param {number} id_number - The patient ID
 * @returns {Promise} - API response
 */
export const submitQuery = async (messages, id_number) => {
  try {
    const response = await apiClient.post('/execute', {
      messages,
      id_number: parseInt(id_number, 10),
    });
    return response.data;
  } catch (error) {
    // Handle different types of errors
    if (error.response) {
      // Server responded with error status
      throw new Error(`Server Error: ${error.response.data?.detail || error.response.statusText}`);
    } else if (error.request) {
      // Network error
      throw new Error('Network Error: Unable to connect to the server. Please check if the server is running.');
    } else {
      // Other error
      throw new Error(`Error: ${error.message}`);
    }
  }
};

export default apiClient;
