# 🏨 Grand Palace Resort – AI Voice Receptionist

**An AI-powered, real-time voice receptionist for a hotel, built using LangGraph, Streamlit, Groq, Deepgram, and ElevenLabs.**

**Author:** Piyush Rathsingh

---

## 📌 Project Overview

Grand Palace Resort AI Voice Receptionist is an AI-powered voice assistant designed to simulate a hotel receptionist.

Guests can speak naturally through their browser microphone, ask questions about the hotel, inquire about rooms and facilities, and request booking assistance. The AI processes their speech, understands their requests, and responds with a generated voice.

The project demonstrates how conversational AI, speech recognition, text-to-speech, and agent workflows can work together to create a voice-based customer experience.

## ✨ Key Features

- **Real-Time Voice Interaction:** Speak naturally with the AI receptionist through a browser microphone.
- **Speech-to-Text:** Converts guest speech into text using Deepgram.
- **AI-Powered Responses:** Generates intelligent and context-aware responses using Groq.
- **Text-to-Speech:** Converts AI responses into natural-sounding speech using ElevenLabs.
- **LangGraph Workflow:** Uses a state-based workflow to process user requests.
- **Hotel Information:** Answers questions about hotel facilities, room types, pricing, and check-in/check-out timings.
- **Booking Assistance:** Collects guest details and helps with room reservation requests.
- **Conversation Context:** Maintains conversation history to support follow-up questions.
- **Simple Interface:** Provides a browser-based voice interaction experience using Streamlit.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangGraph | AI agent workflow and state management |
| LangChain | LLM integration |
| Groq | Large language model inference |
| Deepgram | Speech-to-text |
| ElevenLabs | Text-to-speech |
| Streamlit | Frontend application |
| Streamlit WebRTC | Browser microphone audio processing |
| Requests | API communication |
| Python-dotenv | Environment variable management |

## 🧠 System Architecture

The application follows this voice-processing pipeline:

1. Guest speaks through the browser microphone.
2. Streamlit WebRTC captures the audio.
3. Deepgram converts speech into text.
4. LangGraph processes the request and determines the appropriate workflow.
5. Groq generates an AI response.
6. ElevenLabs converts the response into speech.
7. The browser plays the receptionist's voice response.

### Architecture Flow

```text
          Guest
            |
            v
      Browser Microphone
            |
            v
      Streamlit WebRTC
            |
            v
       Deepgram STT
            |
            v
       LangGraph Agent
            |
            v
        Groq LLM
            |
            v
      ElevenLabs TTS
            |
            v
      Audio Response
            |
            v
           Guest
```

## 🏗️ Project Structure

```text
voice_agent/
│
├── app.py
├── graph.py
├── llm.py
├── state.py
├── requirements.txt
│
├── nodes/
│   ├── intent.py
│   ├── hotel_info.py
│   ├── booking.py
│   └── response.py
│
├── voice/
│   ├── speech_to_text.py
│   └── text_to_speech.py
│
├── tools/
│
├── data/
│
└── .env
```

*Note: This is the intended project structure; retain your actual existing files and folders when sharing the project.*

## 🏨 Hotel Information

The application uses sample hotel information for Grand Palace Resort.

**Hotel:** Grand Palace Resort

**Room Categories:**
- Standard Room – ₹3,000 per night
- Deluxe Room – ₹5,000 per night
- Suite Room – ₹8,000 per night

**Facilities:**
- Swimming pool
- Free Wi-Fi
- Restaurant
- Room service
- Fitness centre
- Parking

**Hotel Timings:**
- Check-in: 2:00 PM
- Check-out: 11:00 AM

*Disclaimer: The hotel information and prices are sample data created for demonstration purposes.*

## ⚙️ Installation and Setup

### 1. Clone or download the project

Download the project ZIP file and extract it, or clone the repository if available.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root directory.

Add your API credentials:

```env
GROQ_API_KEY=your_groq_api_key

DEEPGRAM_API_KEY=your_deepgram_api_key

ELEVENLABS_API_KEY=your_elevenlabs_api_key

ELEVENLABS_VOICE_ID=your_elevenlabs_voice_id
```

Use the exact variable names expected by your Python files. Never publish your actual API keys.

### 5. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

Allow microphone access in your browser and start speaking with the AI receptionist.

## 🔐 API Services

The application integrates three external AI services:

- **Groq:** Generates conversational AI responses.
- **Deepgram:** Provides speech recognition.
- **ElevenLabs:** Generates voice responses.

API credentials are managed through environment variables rather than hardcoded into the source code.

## 🎯 Project Objectives

This project demonstrates practical implementation of:

- AI agent development
- Agent workflows using LangGraph
- Large Language Model integration
- Speech recognition and voice generation
- Real-time audio interaction
- Conversation state management
- API integration
- AI-powered customer support automation

## ⚠️ Demo Limitations

- Hotel details and room prices are sample information.
- Actual room availability is not connected to a live hotel database.
- Booking requests are demonstration workflows and do not represent confirmed hotel reservations.
- Voice functionality requires microphone permission and working external API credentials.
- API usage may be subject to provider limits and charges.

## 🚀 Future Improvements

- Real hotel database integration.
- Actual room availability checking.
- Confirmed reservation management.
- Multilingual voice support.
- Faster streaming voice responses.
- Deployment to a cloud hosting platform.
- Integration with hotel management systems.

## 👨‍💻 Author

**Piyush Raj singh**

AI Engineer | Agentic AI | Generative AI | LangGraph

This project was developed as a practical demonstration of AI-powered voice agents and intelligent hotel receptionist automation.

---

**Grand Palace Resort – AI Voice Receptionist**

*Making hotel interactions smarter through conversational AI.*
