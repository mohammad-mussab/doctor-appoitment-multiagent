import { useState } from 'react';
import Header from './components/Header';
import QueryForm from './components/QueryForm';
import ResponseDisplay from './components/ResponseDisplay';
import { submitQuery } from './services/api';
import styles from './styles/App.module.css';

/**
 * Main App component for the Hospital Appointment System
 * Manages state for patient ID, query, response, loading, and error states
 */
function App() {
  // State management as specified in requirements
  const [patientId, setPatientId] = useState(''); // PERSISTENT - remains after submission
  const [query, setQuery] = useState('');
  const [response, setResponse] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  /**
   * Handle form submission
   * Validates inputs, makes API call, and manages state updates
   */
  const handleSubmit = async () => {
    // Clear previous error
    setError('');
    setLoading(true);

    try {
      // Make API call
      const result = await submitQuery(query, patientId);
      
      // Extract response from the messages array
      let responseText = '';
      if (result.messages && Array.isArray(result.messages)) {
        // Get the last message content (AI response)
        const lastMessage = result.messages[result.messages.length - 1];
        responseText = lastMessage?.content || 'No response received from the system.';
      } else {
        responseText = 'Invalid response format received from the system.';
      }
      
      setResponse(responseText);
      setQuery(''); // Clear query field after successful submission
      
    } catch (err) {
      setError(err.message);
      setResponse(''); // Clear previous response on error
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className={styles.app}>
      <Header />
      
      <main className={styles.main}>
        <div className={styles.container}>
          <QueryForm
            patientId={patientId}
            query={query}
            onPatientIdChange={setPatientId}
            onQueryChange={setQuery}
            onSubmit={handleSubmit}
            loading={loading}
          />
          
          <ResponseDisplay
            response={response}
            loading={loading}
            error={error}
          />
        </div>
      </main>
    </div>
  );
}

export default App;
