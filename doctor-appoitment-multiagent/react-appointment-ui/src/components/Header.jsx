import { FaHospital } from 'react-icons/fa';
import styles from '../styles/Header.module.css';

/**
 * Header component with hospital logo and title
 */
const Header = () => {
  return (
    <header className={styles.header}>
      <div className={styles.logoContainer}>
        <FaHospital className={styles.logo} />
        <div className={styles.titleContainer}>
          <h1 className={styles.title}>Hospital Appointment System</h1>
          <p className={styles.subtitle}>AI-Powered Healthcare Assistant</p>
        </div>
      </div>
    </header>
  );
};

export default Header;
