import styles from '../styles/LoadingSpinner.module.css';

/**
 * Loading spinner component with orange theme
 */
const LoadingSpinner = () => {
  return (
    <div className={styles.spinnerContainer}>
      <div className={styles.spinner}></div>
      <p className={styles.loadingText}>Processing your request...</p>
    </div>
  );
};

export default LoadingSpinner;
