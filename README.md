# 🔭 Astro AI Agent

**Your Personal AI Astrophotography Assistant**

An intelligent AI-powered application that provides real-time astrophotography guidance based on your phone model and celestial target. Get personalized camera settings, detailed instructions, and sky navigation help powered by advanced AI models.

---

## 📋 Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [API Endpoints](#api-endpoints)
- [Usage](#usage)
- [Architecture](#architecture)
- [Technologies Used](#technologies-used)
- [Troubleshooting](#troubleshooting)
- [License](#license)
- [Author](#author)

---

## ✨ Features

- 📱 **Phone Model Detection** - Automatically fetch camera specifications for your smartphone
- 🎯 **Target Classification** - Identify and analyze astronomical targets (Moon, Jupiter, Milky Way, etc.)
- 📸 **Smart Camera Settings** - AI-generated optimal ISO, shutter speed, and lens configuration
- 🧭 **Sky Navigation** - Get detailed directions to locate your target in the night sky
- 🤖 **AI-Powered Explanations** - Step-by-step instructions with pro tips using Gemini AI
- 💾 **Debug Mode** - View raw API responses for development and troubleshooting
- 🎨 **Beautiful UI** - Modern Streamlit interface designed like a mobile app

---

## 📁 Project Structure

```
Ai Agent/
├── backend/
│   ├── ai/                          # AI Model Layer
│   │   ├── base.py                  # Base AIExplainer class
│   │   ├── gemini.py                # Gemini AI implementation
│   │   ├── direction_explainer.py   # Direction explanation logic
│   │   └── factory.py               # AI engine factory
│   ├── api/
│   │   ├── main.py                  # FastAPI backend server
│   │   └── __init__.py
│   ├── engines/                     # Business Logic Layer
│   │   ├── phone_specs.py           # Phone specification database
│   │   ├── target_classifier.py     # Target classification logic
│   │   ├── lens_selector.py         # Lens selection logic
│   │   ├── decision_engine.py       # Camera settings decision engine
│   │   ├── ai_explainer.py          # AI explanation orchestration
│   │   ├── ai_direction.py          # AI direction generation
│   │   ├── direction_engine.py      # Direction data processing
│   │   └── __init__.py
│   ├── prompts/                     # AI Prompts
│   │   ├── explainer_prompt.txt     # Instructions explanation prompt
│   │   └── direction_prompt.txt     # Direction explanation prompt
│   ├── data/                        # Data layer
│   │   └── __init__.py
│   ├── utils/                       # Utility functions
│   │   └── __init__.py
│   ├── __init__.py
│   └── __pycache__/
├── frontend/
│   ├── app.py                       # Streamlit frontend application
│   └── __init__.py
├── LICENSE                          # License file
├── README.md                        # This file
└── .gitignore

```

---

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+** ([Download](https://www.python.org/downloads/))
- **pip** (comes with Python)
- **Git** (optional, for version control)

### Required Python Libraries:

- `fastapi` - Backend API framework
- `uvicorn` - ASGI server for FastAPI
- `streamlit` - Frontend framework
- `requests` - HTTP client for API communication
- `pydantic` - Data validation
- `google-generativeai` - Gemini AI API client

---

## 🚀 Installation

### Step 1: Clone the Repository

```bash
cd D:\Python\python
# Repository should already be in "Ai Agent" folder
cd "Ai Agent"
```

### Step 2: Create a Virtual Environment (Recommended)

```bash
python -m venv venv
# Activate virtual environment
venv\Scripts\activate
```

### Step 3: Install Dependencies

Create a `requirements.txt` file with the following content:

```
fastapi==0.109.0
uvicorn==0.27.0
streamlit==1.29.0
requests==2.31.0
pydantic==2.5.0
google-generativeai==0.3.1
python-multipart==0.0.6
```

Then install:

```bash
pip install -r requirements.txt
```

---

## ⚙️ Configuration

### 1. Set Up Google Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Create a new API key
3. Set it as an environment variable:

**On Windows (PowerShell):**
```powershell
$env:GOOGLE_API_KEY = "your-api-key-here"
```

**On Windows (Command Prompt):**
```cmd
set GOOGLE_API_KEY=your-api-key-here
```

**Or create a `.env` file:**
```
GOOGLE_API_KEY=your-api-key-here
```

### 2. Backend Configuration

The backend runs on `http://127.0.0.1:8000` by default. Modify the port in `backend/api/main.py` if needed.

### 3. Frontend Configuration

The frontend connects to the backend at `http://127.0.0.1:8000`. Ensure this URL is correct in `frontend/app.py` (line 84).

---

## ▶️ Running the Application

### Terminal 1: Start the Backend Server

```bash
# Make sure you're in the Ai Agent directory
cd "D:\Python\python\Ai Agent"

# Activate virtual environment (if not already activated)
venv\Scripts\activate

# Run the backend
uvicorn backend.api.main:app --reload --host 127.0.0.1 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

### Terminal 2: Start the Frontend Application

```bash
# Open a new terminal/PowerShell window
cd "D:\Python\python\Ai Agent"

# Activate virtual environment
venv\Scripts\activate

# Run the frontend
streamlit run frontend/app.py
```

You should see:
```
You can now view your Streamlit app in your browser.
Local URL: http://localhost:8501
```

### Access the Application

Open your browser and go to:
```
http://localhost:8501
```

---

## 🔌 API Endpoints

### 1. Root Endpoint
```
GET /
```

**Response:**
```json
{
  "message": "AI Agent is running 🚀"
}
```

### 2. Analyze Endpoint
```
POST /analyze
```

**Request Body:**
```json
{
  "phone_name": "Galaxy S23 Ultra",
  "target": "Moon"
}
```

**Response:**
```json
{
  "phone_model": "Galaxy S23 Ultra",
  "target": "Moon",
  "lens": "50mm",
  "settings": {
    "iso": 200,
    "shutter": "1/100"
  },
  "explanation": {
    "steps": [
      {
        "title": "Step 1: Focus",
        "instruction": "Use manual focus..."
      }
    ],
    "expectation": "Your photos will be sharp and well-exposed..."
  },
  "direction_ai": {
    "explanation": "The Moon is located in the southern sky..."
  }
}
```

---

## 📖 Usage Guide

### Basic Workflow

1. **Start the Application** - Run both backend and frontend services
2. **Enter Phone Model** - e.g., "Galaxy S23 Ultra", "iPhone 15 Pro", "Pixel 8"
3. **Enter Target** - e.g., "Moon", "Jupiter", "Milky Way", "Saturn"
4. **Generate Guide** - Click the "🚀 Generate Guide" button
5. **View Results**:
   - 📸 Camera Setup section shows optimal settings
   - 📝 Detailed Instructions show step-by-step guidance
   - 🧭 Sky Location shows where to find your target

### Debug Mode

Enable "Show Raw Debug Data" in the sidebar to see the complete API response in JSON format. Useful for development and troubleshooting.

---

## 🏗️ Architecture

### Three-Tier Architecture

```
┌─────────────────────────────────────────────┐
│         FRONTEND (Streamlit)                │
│    - User Interface                         │
│    - Form Inputs & Results Display          │
└────────────────┬────────────────────────────┘
                 │ HTTP REST (JSON)
┌────────────────▼────────────────────────────┐
│         BACKEND (FastAPI)                   │
│    - API Endpoints                          │
│    - Request Processing                     │
└────────────────┬────────────────────────────┘
                 │
    ┌────────────┼────────────┐
    │            │            │
┌───▼──┐  ┌──────▼──────┐  ┌─▼──────┐
│ AI   │  │  Engines    │  │  Data  │
│Layer │  │  Layer      │  │ Layer  │
└──────┘  └─────────────┘  └────────┘
```

### Data Flow

```
User Input (Phone + Target)
    ↓
Phone Specs Engine → Get camera capabilities
    ↓
Target Classifier → Classify celestial object
    ↓
Lens Selector → Choose optimal lens
    ↓
Decision Engine → Calculate camera settings (ISO, Shutter)
    ↓
AI Explainer (Gemini) → Generate step-by-step instructions
    ↓
AI Direction Engine → Generate sky navigation help
    ↓
Return Results to Frontend
    ↓
Display Beautiful UI
```

---

## 🛠️ Technologies Used

| Technology | Purpose |
|-----------|---------|
| **FastAPI** | Backend REST API framework |
| **Streamlit** | Frontend UI framework |
| **Uvicorn** | ASGI server |
| **Google Gemini AI** | AI explanations & directions |
| **Pydantic** | Data validation |
| **Requests** | HTTP client library |
| **Python 3.8+** | Programming language |

---

## 🐛 Troubleshooting

### Issue: "Could not connect to the Backend"

**Solution:**
1. Ensure the backend server is running (`uvicorn backend.api.main:app --reload`)
2. Check that the backend is running on `http://127.0.0.1:8000`
3. Verify the API URL in `frontend/app.py` line 84 matches your backend URL

### Issue: "API Error: 500"

**Solution:**
1. Check backend console for error messages
2. Verify GOOGLE_API_KEY environment variable is set
3. Check that the AI model is accessible
4. Enable Debug Mode in the frontend to see raw response

### Issue: "No location data available"

**Solution:**
1. Ensure the target name is spelled correctly
2. The target might not be available for the current location/time
3. Check the AI model response in Debug Mode

### Issue: AttributeError or ImportError

**Solution:**
1. Ensure all dependencies are installed: `pip install -r requirements.txt`
2. Verify Python version is 3.8+: `python --version`
3. Activate the virtual environment

### Issue: Port Already in Use

**Solution:**
1. Change the port in your command:
   ```bash
   uvicorn backend.api.main:app --reload --host 127.0.0.1 --port 8001
   ```
2. Update the API URL in `frontend/app.py` accordingly

---

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Google Gemini API Docs](https://ai.google.dev/)
- [Uvicorn Documentation](https://www.uvicorn.org/)

---

## 📄 License

This project is licensed under the terms specified in the LICENSE file.

---

## 👨‍💻 Author

**Krish Savani**

- 🌟 Creator of Astro AI Guide
- 🔭 Astrophotography Enthusiast
- 🤖 AI/ML Developer

---

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Improve documentation
- Submit pull requests

---

## 📞 Support

For issues, questions, or suggestions:
1. Check the [Troubleshooting](#troubleshooting) section
2. Enable Debug Mode to see detailed error messages
3. Check the backend console for server errors

---

**Happy Astrophotography! 🌙✨**
