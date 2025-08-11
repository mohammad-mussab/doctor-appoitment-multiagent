import LoadingSpinner from './LoadingSpinner';
import styles from '../styles/ResponseDisplay.module.css';

/**
 * Response display component that shows the latest response from the AI system
 * @param {Object} props - Component props
 * @param {string} props.response - The response text to display
 * @param {boolean} props.loading - Loading state
 * @param {string} props.error - Error message if any
 */
const ResponseDisplay = ({ response, loading, error }) => {
  if (loading) {
    return (
      <div className={styles.container}>
        <LoadingSpinner />
      </div>
    );
  }

  if (error) {
    return (
      <div className={styles.container}>
        <div className={styles.errorCard}>
          <h3 className={styles.errorTitle}>Error</h3>
          <p className={styles.errorMessage}>{error}</p>
          <p className={styles.errorHint}>
            Please check if the server is running and try again.
          </p>
        </div>
      </div>
    );
  }

  if (!response) {
    return (
      <div className={styles.container}>
        <div className={styles.placeholderCard}>
          <h3 className={styles.placeholderTitle}>Welcome to the Hospital Appointment System</h3>
          <p className={styles.placeholderText}>
            Enter your Patient ID and ask any question about doctor availability, 
            appointments, or hospital information. Our AI assistant is here to help you.
          </p>
        </div>
      </div>
    );
  }

  return (
    <div className={styles.container}>
      <div className={styles.responseCard}>
        <h3 className={styles.responseTitle}>AI Assistant Response</h3>
        <div className={styles.responseContent}>
          {response}
        </div>
      </div>
    </div>
  );
};

export default ResponseDisplay;
