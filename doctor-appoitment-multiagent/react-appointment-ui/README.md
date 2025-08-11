# Hospital Appointment System - React UI

A modern, minimalist React-based user interface for the Doctor Appointment System that replaces the Streamlit interface. This single-page application provides a clean, professional interface for querying the hospital appointment AI system.

## Features

- **Modern React 18+ Interface**: Built with functional components and hooks
- **Professional Medical Design**: Orange and white color scheme with clean, minimalist styling
- **Real-time AI Integration**: Connects to FastAPI backend for intelligent appointment assistance
- **Form Validation**: Client-side validation for patient ID and query inputs
- **Loading States**: Professional loading indicators and error handling
- **Responsive Design**: Optimized for desktop use with professional medical appearance

## Tech Stack

- **Frontend**: React 18+ with functional components and hooks
- **Styling**: CSS Modules for component-scoped styling
- **HTTP Client**: Axios for API communication
- **Build Tool**: Vite for fast development and building
- **Icons**: React Icons for professional medical iconography

## Prerequisites

Before running the application, ensure you have:

1. **Node.js** (version 16 or higher)
2. **npm** or **yarn** package manager
3. **Backend API running** on `http://127.0.0.1:8000`

## Installation

1. **Navigate to the project directory:**
   ```bash
   cd react-appointment-ui
   ```

2. **Install dependencies:**
   ```bash
   npm install
   # or
   yarn install
   ```

## Running the Application

1. **Start the development server:**
   ```bash
   npm run dev
   # or
   yarn dev
   ```

2. **Open your browser and navigate to:**
   ```
   http://localhost:5173
   ```

3. **Ensure the backend API is running:**
   - The FastAPI backend should be running on `http://127.0.0.1:8000`
   - The React app will communicate with the `/execute` endpoint

## Usage

1. **Enter Patient ID**: Input your patient ID number (required, persistent across queries)
2. **Ask Your Question**: Type your query about doctor availability, appointments, or hospital information
3. **Submit Query**: Click "Submit Query" to get AI-powered assistance
4. **View Response**: The AI response will appear in the response area below

### Example Queries

- "What doctors are available today?"
- "I need to schedule an appointment with a cardiologist"
- "What are the visiting hours for the emergency department?"
- "Can you help me reschedule my appointment?"

## API Integration

The application connects to the FastAPI backend with the following configuration:

- **Base URL**: `http://127.0.0.1:8000`
- **Endpoint**: `/execute`
- **Method**: POST
- **Request Format**:
  ```json
  {
    "messages": "user query text",
    "id_number": 123456
  }
  ```

## Project Structure

```
src/
├── components/
│   ├── Header.jsx              # Hospital logo and title
│   ├── QueryForm.jsx           # Patient ID and query input form
│   ├── ResponseDisplay.jsx     # AI response display with loading states
│   └── LoadingSpinner.jsx      # Loading indicator component
├── styles/
│   ├── Header.module.css       # Header component styles
│   ├── QueryForm.module.css    # Form component styles
│   ├── ResponseDisplay.module.css # Response display styles
│   ├── LoadingSpinner.module.css  # Loading spinner styles
│   └── App.module.css          # Main app styles
├── services/
│   └── api.js                  # API integration with error handling
├── App.jsx                     # Main application component
├── main.jsx                    # React app entry point
└── index.css                   # Global styles and CSS variables
```

## Design System

### Color Palette
- **Primary Orange**: #FF6B35 (buttons, accents, branding)
- **Secondary White**: #FFFFFF (cards, backgrounds)
- **Text Primary**: #333333 (main text)
- **Text Secondary**: #666666 (secondary text)
- **Background**: #F8F9FA (page background)
- **Error Red**: #dc3545 (error states)

### Typography
- **Font Family**: Inter (Google Fonts)
- **Weights**: 400 (regular), 500 (medium), 600 (semibold), 700 (bold)

## Building for Production

```bash
npm run build
# or
yarn build
```

The built files will be in the `dist/` directory.

## Error Handling

The application includes comprehensive error handling for:

- **Network Errors**: When the backend server is unreachable
- **Server Errors**: When the API returns error responses
- **Validation Errors**: When required fields are missing or invalid
- **Timeout Errors**: When requests take too long to complete

## Browser Support

This application is optimized for modern browsers including:
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Development

### Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run lint` - Run ESLint

### Adding New Features

1. Create new components in `src/components/`
2. Add corresponding CSS modules in `src/styles/`
3. Update the main `App.jsx` to integrate new components
4. Follow the existing design system and coding patterns

## Troubleshooting

### Common Issues

1. **"Network Error" when submitting queries**
   - Ensure the FastAPI backend is running on `http://127.0.0.1:8000`
   - Check if the `/execute` endpoint is accessible

2. **Styling issues**
   - Clear browser cache and refresh
   - Ensure all CSS modules are properly imported

3. **Dependencies not installing**
   - Delete `node_modules/` and `package-lock.json`
   - Run `npm install` again

## Contributing

1. Follow the existing code style and component structure
2. Use CSS Modules for styling
3. Ensure all components are properly documented
4. Test with the backend API before submitting changes

## License

This project is part of the Doctor Appointment Multi-Agent system.

## Expanding the ESLint configuration

If you are developing a production application, we recommend using TypeScript with type-aware lint rules enabled. Check out the [TS template](https://github.com/vitejs/vite/tree/main/packages/create-vite/template-react-ts) for information on how to integrate TypeScript and [`typescript-eslint`](https://typescript-eslint.io) in your project.
