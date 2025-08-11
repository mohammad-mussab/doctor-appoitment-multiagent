# Doctor Appointment Multi-Agent System

A sophisticated AI-powered hospital appointment management system that combines multi-agent architecture with modern web technologies to provide intelligent appointment booking, information retrieval, and patient assistance.

## 🏥 Project Overview

This system features a **multi-agent architecture** built with LangGraph that intelligently routes patient queries to specialized agents:

- **Supervisor Agent**: Routes queries to appropriate specialized agents
- **Information Agent**: Handles doctor availability, hospital FAQs, and general information
- **Booking Agent**: Manages appointment scheduling, cancellation, and rescheduling

The system includes both a **FastAPI backend** and a **modern React frontend** for seamless user interaction.

## 🚀 Key Features

### Multi-Agent Intelligence
- **Smart Query Routing**: Automatically determines whether queries need information lookup or booking actions
- **Specialized Agents**: Each agent is optimized for specific tasks with relevant tools
- **Structured Output**: Uses Pydantic models for reliable data validation and type safety

### Appointment Management
- **Doctor Availability Checking**: Search by specific doctor or medical specialization
- **Appointment Booking**: Schedule appointments with available doctors
- **Appointment Management**: Cancel or reschedule existing appointments
- **Patient ID Tracking**: Persistent patient identification across sessions

### Knowledge Base Integration
- **Hospital Information**: Powered by Pinecone vector database for intelligent FAQ responses
- **Real-time Data**: CSV-based appointment data with live availability updates
- **Comprehensive Coverage**: Operating hours, insurance, services, and policies

### Modern User Interface
- **React 18+ Frontend**: Professional medical-themed UI with orange branding
- **Real-time Communication**: Seamless API integration with loading states
- **Form Validation**: Input validation for patient IDs and queries
- **Responsive Design**: Modern UX with CSS Modules and React Icons

## 🛠️ Technology Stack

### Backend
- **Python 3.8+**
- **FastAPI**: High-performance API framework
- **LangChain**: LLM orchestration and tool integration
- **LangGraph**: Multi-agent workflow management
- **Pinecone**: Vector database for knowledge retrieval
- **OpenAI GPT-4**: Language model for intelligent responses
- **Pandas**: Data manipulation for appointment records

### Frontend
- **React 18+**: Modern UI framework
- **Vite**: Fast build tooling
- **Axios**: HTTP client for API communication
- **CSS Modules**: Component-scoped styling
- **React Icons**: Medical iconography

### Data Storage
- **CSV Files**: Appointment and availability data
- **Pinecone Vector DB**: Hospital knowledge base
- **Environment Variables**: Secure API key management

## 📋 Prerequisites

Before running this project, ensure you have:

1. **Python 3.8+** installed
2. **Node.js 16+** and npm installed
3. **OpenAI API Key** (for GPT-4 access)
4. **Pinecone API Key** (for knowledge base)

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd doctor-appoitment-multiagent
```

### 2. Backend Setup

#### Install Python Dependencies
```bash
pip install -r requirements.txt
```

#### Environment Configuration
Create a `.env` file in the root directory:
```env
OPENAI_API_KEY=your_openai_api_key_here
PINECONE_API_KEY=your_pinecone_api_key_here
```

#### Initialize Pinecone Knowledge Base
```bash
python pinecone_setup.py
```

### 3. Frontend Setup

#### Navigate to React UI Directory
```bash
cd react-appointment-ui
```

#### Install Node Dependencies
```bash
npm install
```

## 🚀 Running the Application

### 1. Start the Backend Server
From the root directory:
```bash
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

The FastAPI backend will be available at: `http://127.0.0.1:8000`

### 2. Start the Frontend Development Server
In a new terminal, from the `react-appointment-ui` directory:
```bash
npm run dev
```

The React frontend will be available at: `http://localhost:5173`

### 3. Access the Application
Open your browser and navigate to `http://localhost:5173` to use the appointment system.

## 📖 Usage Guide

### Patient Interface
1. **Enter Patient ID**: Provide your 7-8 digit patient identification number
2. **Submit Query**: Ask questions or make requests in natural language
3. **Get AI Response**: Receive intelligent responses from specialized agents

### Example Queries

#### Information Queries
- "What are the hospital opening hours?"
- "Is Dr. John Doe available on 15-01-2025?"
- "Show me available dentists for tomorrow"
- "What insurance do you accept?"

#### Booking Queries
- "Book an appointment with Dr. Sarah Wilson on 20-01-2025 at 10:00"
- "Cancel my appointment with Dr. Kevin Anderson on 18-01-2025 14:30"
- "Reschedule my appointment from 15-01-2025 09:00 to 16-01-2025 11:00 with Dr. Lisa Brown"

## 🏗️ Project Structure

```
doctor-appoitment-multiagent/
├── agent.py                    # Main multi-agent orchestration
├── main.py                     # FastAPI server and endpoints
├── requirements.txt            # Python dependencies
├── pinecone_setup.py          # Knowledge base initialization
├── .env                       # Environment variables (create this)
├── data/
│   ├── doctor_availability.csv # Appointment data
│   └── hospital_kb.txt         # Hospital knowledge base
├── data_models/
│   └── models.py              # Pydantic data validation models
├── toolkit/
│   ├── toolkits.py            # Agent tools and functions
│   └── pinecone_retriever.py  # Vector database integration
├── utils/
│   └── llms.py                # LLM model configuration
├── prompt_library/
│   └── prompt.py              # System prompts for agents
└── react-appointment-ui/      # React frontend
    ├── src/
    │   ├── components/         # React components
    │   ├── services/          # API integration
    │   └── styles/            # CSS modules
    └── package.json           # Node dependencies
```

## 🔧 API Documentation

### FastAPI Endpoints

#### POST `/execute`
Execute a query through the multi-agent system.

**Request Body:**
```json
{
  "id_number": 12345678,
  "messages": "Book an appointment with Dr. John Doe tomorrow at 2 PM"
}
```

**Response:**
```json
{
  "messages": [
    {
      "content": "I've successfully booked your appointment with Dr. John Doe for tomorrow at 2:00 PM.",
      "type": "ai"
    }
  ]
}
```

## 🤖 Multi-Agent Architecture

### Agent Flow
1. **User Query** → **Supervisor Agent** (analyzes intent)
2. **Supervisor** → **Information Agent** (for availability/FAQ queries)
3. **Supervisor** → **Booking Agent** (for appointment actions)
4. **Agent Response** → **User Interface**

### Available Tools
- `check_availability_by_doctor`: Check specific doctor availability
- `check_availability_by_specialization`: Check availability by medical specialty
- `set_appointment`: Book new appointments
- `cancel_appointment`: Cancel existing appointments
- `reschedule_appointment`: Modify appointment times
- `get_hospital_information`: Retrieve hospital FAQs and policies

## 📊 Data Models

### Date Formats
- **Date**: `DD-MM-YYYY` (e.g., "15-01-2025")
- **DateTime**: `DD-MM-YYYY HH:MM` (e.g., "15-01-2025 14:30")

### Available Doctors
- Kevin Anderson, Robert Martinez, Susan Davis, Daniel Miller, Sarah Wilson
- Michael Green, Lisa Brown, Jane Smith, Emily Johnson, John Doe

### Medical Specializations
- General Dentist, Cosmetic Dentist, Prosthodontist, Pediatric Dentist
- Emergency Dentist, Oral Surgeon, Orthodontist

## 🔒 Security & Configuration

### Environment Variables
Ensure these are set in your `.env` file:
- `OPENAI_API_KEY`: Your OpenAI API key for GPT-4 access
- `PINECONE_API_KEY`: Your Pinecone API key for knowledge base

### CORS Configuration
The backend is configured to accept requests from:
- `http://localhost:5173` (Vite default)
- `http://127.0.0.1:5173`
- `http://localhost:3000` (Alternative React port)
- `http://127.0.0.1:3000`

## 🐛 Troubleshooting

### Common Issues

#### OpenAI API Connection
- Verify your `OPENAI_API_KEY` is correctly set
- Check internet connectivity
- Ensure API key has sufficient credits

#### Pinecone Setup
- Run `python pinecone_setup.py` to initialize the knowledge base
- Verify `PINECONE_API_KEY` is correctly configured

#### Frontend Connection
- Ensure backend is running on port 8000
- Check CORS configuration if requests fail
- Verify React dev server is on port 5173

#### Data Validation Errors
- Patient IDs must be 7-8 digits
- Dates must follow `DD-MM-YYYY` format
- Doctor names must match exactly (case-sensitive)

## 🧪 Development

### Running Tests
```bash
# Test LLM connection
python utils/llms.py

# Test individual tools
python toolkit/toolkits.py
```

### Adding New Doctors
Update the doctor list in `toolkit/toolkits.py` and add corresponding data to `data/doctor_availability.csv`.

### Extending Knowledge Base
Add new Q&A pairs to `data/hospital_kb.txt` and re-run `pinecone_setup.py`.

## 📝 License

This project is licensed under the MIT License.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

For technical support or questions about this project, please create an issue in the repository.

---

**Built with ❤️ using LangGraph, FastAPI, and React**