import { useState } from 'react';
import styles from '../styles/QueryForm.module.css';

/**
 * Query form component with Patient ID and Query text area
 * @param {Object} props - Component props
 * @param {string} props.patientId - Current patient ID value
 * @param {string} props.query - Current query value
 * @param {Function} props.onPatientIdChange - Handler for patient ID changes
 * @param {Function} props.onQueryChange - Handler for query changes
 * @param {Function} props.onSubmit - Handler for form submission
 * @param {boolean} props.loading - Loading state
 */
const QueryForm = ({
  patientId,
  query,
  onPatientIdChange,
  onQueryChange,
  onSubmit,
  loading
}) => {
  const [errors, setErrors] = useState({});

  const validateForm = () => {
    const newErrors = {};
    
    if (!patientId.trim()) {
      newErrors.patientId = 'Patient ID is required';
    } else if (!/^\d+$/.test(patientId.trim())) {
      newErrors.patientId = 'Patient ID must be a number';
    }
    
    if (!query.trim()) {
      newErrors.query = 'Query is required';
    }
    
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (validateForm() && !loading) {
      onSubmit();
    }
  };

  return (
    <form className={styles.form} onSubmit={handleSubmit}>
      <div className={styles.inputGroup}>
        <label htmlFor="patientId" className={styles.label}>
          Patient ID
        </label>
        <input
          id="patientId"
          type="number"
          value={patientId}
          onChange={(e) => onPatientIdChange(e.target.value)}
          placeholder="Enter your patient ID"
          className={`${styles.input} ${errors.patientId ? styles.inputError : ''}`}
          disabled={loading}
        />
        {errors.patientId && (
          <span className={styles.errorText}>{errors.patientId}</span>
        )}
      </div>

      <div className={styles.inputGroup}>
        <label htmlFor="query" className={styles.label}>
          How can we help you today?
        </label>
        <textarea
          id="query"
          value={query}
          onChange={(e) => onQueryChange(e.target.value)}
          placeholder="Ask about doctor availability, appointments, or hospital information..."
          className={`${styles.textarea} ${errors.query ? styles.inputError : ''}`}
          rows={4}
          disabled={loading}
        />
        {errors.query && (
          <span className={styles.errorText}>{errors.query}</span>
        )}
      </div>

      <button
        type="submit"
        className={`${styles.submitButton} ${loading ? styles.buttonDisabled : ''}`}
        disabled={loading}
      >
        {loading ? 'Processing...' : 'Submit Query'}
      </button>
    </form>
  );
};

export default QueryForm;
