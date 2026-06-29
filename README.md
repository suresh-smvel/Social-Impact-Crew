# 🌍 AgentVerse CrewAI Tamil Meme Generator

An AI-powered multi-agent application built using **CrewAI**, **LiteLLM**, and **Groq LLM** that generates **Tamil social awareness memes** based on real-time city weather and pollution data.

The project demonstrates how multiple AI agents collaborate to collect environmental information, analyze it, and produce engaging Tamil memes that raise awareness about social and environmental issues.

---

## 📌 Project Overview

This project uses the **CrewAI Multi-Agent Framework** to automate the complete workflow of:

1. Accepting a city name from the user.
2. Fetching real-time weather information.
3. Fetching air pollution information.
4. Analyzing environmental conditions.
5. Generating a creative Tamil meme based on the collected data.

Instead of a single AI model performing all tasks, multiple specialized AI agents collaborate to complete the workflow efficiently.

---

# 🚀 Features

- 🌦️ Real-time Weather Analysis
- 🌫️ Air Pollution Analysis
- 🤖 Multi-Agent Collaboration using CrewAI
- 🧠 AI-powered Decision Making
- 😂 Automatic Tamil Meme Generation
- 📍 User Input Based (Any City)
- ⚡ Fast Response using Groq LLM
- 🛠 Modular Project Structure
- 🔄 Easy to Extend with New Agents

---

# 🏗 Project Architecture

```
                User
                  │
                  ▼
        Enter City Name
                  │
                  ▼
        CrewAI Multi-Agent Workflow
                  │
        ┌─────────┴──────────┐
        ▼                    ▼
 Weather Agent         Pollution Agent
        │                    │
        └─────────┬──────────┘
                  ▼
          Analysis Agent
                  │
                  ▼
          Meme Generator Agent
                  │
                  ▼
          Tamil Meme Output
```

---

# 🧠 Agents Used

## 🌦 Weather Agent

Responsibilities:

- Collect current weather information
- Analyze temperature
- Analyze humidity
- Identify weather conditions

---

## 🌫 Pollution Agent

Responsibilities:

- Fetch Air Quality Index (AQI)
- Analyze pollution level
- Identify environmental conditions

---

## 📊 Analysis Agent

Responsibilities:

- Combine weather and pollution reports
- Determine the city's overall environmental status
- Prepare structured information for meme generation

---

## 😂 Tamil Meme Generator Agent

Responsibilities:

- Generate funny and engaging Tamil memes
- Maintain social awareness
- Produce human-readable output

---

# 🛠 Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| CrewAI | Multi-Agent Framework |
| LiteLLM | LLM Integration |
| Groq API | Large Language Model |
| Requests | API Calls |
| FastAPI | Backend Support |
| OpenWeather API | Weather Data |
| Open-Meteo API | Geocoding |
| VS Code | Development IDE |

---

# 📂 Project Structure

```
AgentVerse-CrewAI-Tamil-Meme/

│
├── src/
│   └── social_impact_crew/
│       ├── config/
│       │   ├── agents.yaml
│       │   └── tasks.yaml
│       │
│       ├── tools/
│       │   ├── weather_tool.py
│       │   ├── pollution_tool.py
│       │   └── geocoding_tool.py
│       │
│       ├── crew.py
│       ├── main.py
│       └── __init__.py
│
├── .env
├── pyproject.toml
├── README.md
└── requirements.txt
```

---

# ⚙ Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/AgentVerse-CrewAI-Tamil-Meme.git

cd AgentVerse-CrewAI-Tamil-Meme
```

---

## Create Virtual Environment

Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -e .
```

or

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file.

```
GROQ_API_KEY=YOUR_GROQ_API_KEY

OTEL_SDK_DISABLED=true

CREWAI_DISABLE_TELEMETRY=true

CREWAI_DISABLE_TRACING=true
```

---

# ▶ Run Project

```bash
python -m social_impact_crew.main
```

Example:

```
City: Chennai
```

Output:

```
🌦 Weather Analysis

Temperature : 34°C

Humidity : 72%

Air Quality : Moderate

Tamil Meme

"சென்னையில் வெயிலும் மாசும் போட்டி போட்டுக் கொண்டிருக்கின்றன!
முகக்கவசம் மட்டும் போதாது...
மரங்களையும் வளர்ப்போம்! 🌱😂"
```

---

# ⚙ Workflow

```
User Input

↓

Geocoding

↓

Weather API

↓

Pollution API

↓

CrewAI Agents

↓

Analysis

↓

Tamil Meme Generation
```

---

# 📈 Future Improvements

- Image Meme Generation
- AI Voice Narration
- Web Dashboard
- Mobile Application
- Multi-Language Support
- Historical Weather Comparison
- Location Detection
- Social Media Sharing
- Meme Image Templates

---

# 🎯 Learning Outcomes

This project demonstrates:

- Multi-Agent AI Systems
- CrewAI Framework
- Prompt Engineering
- LLM Integration
- API Integration
- Real-Time Data Processing
- AI Workflow Design
- Python Backend Development

---

# 📸 Sample Output

```
Enter City:

Chennai

----------------------------------

Weather Report

Temperature : 34°C

Humidity : 70%

Air Quality : Moderate

----------------------------------

Generated Tamil Meme

"வெயிலும் மாசும் சேர்ந்து சென்னை மக்களை சோதிக்கிறது!
நிழலும் மரமும் நடுவோம்... இல்லையெனில் AC தான் நண்பன்! 😂🌳"
```

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a new branch.
3. Commit your changes.
4. Push to your branch.
5. Open a Pull Request.

---

# 📄 License

This project is developed for educational and research purposes.

Feel free to modify and extend it.

---

# 👨‍💻 Author

**Suresh Murugavel**

Master of Computer Applications (MCA)

Sathyabama Institute of Science and Technology

GitHub: https://github.com/yourusername

---

# ⭐ If you like this project

Give this repository a ⭐ on GitHub and share it with others!
