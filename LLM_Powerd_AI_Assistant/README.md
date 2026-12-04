# LLM-Powered Voice & Chat Assistant (SIRI)

A Streamlit-based voice and text conversational assistant powered by the **Groq API**, featuring speech-to-text input (`SpeechRecognition`) and text-to-speech output (`pyttsx3`).

## Features

- **Voice Input (Speech-to-Text):** Captures microphone audio for up to 10 seconds with 1-second ambient noise calibration and transcribes speech using Google Speech Recognition (`recognizer.recognize_google`).
- **LLM Chat & Conversation Memory:** Maintains session-based chat history (`st.session_state.chat_history`) and sends prompts to Groq using `openai/gpt-oss-120b` (`temperature = 0.7`) with a concise one-line assistant system prompt.
- **Voice Output (Text-to-Speech):** Speaks assistant responses aloud via `pyttsx3` with a toggleable enable/disable checkbox and voice gender selection (`girl` / `boy`).
- **Text Input & Controls:** Supports typing queries directly in the sidebar, clearing the displayed conversation history, and viewing turns in Streamlit's chat message layout.

## Project Structure

```text
.
├── main.py              # Main Streamlit application script
├── .env                # Environment variables (stores GROQ_API_KEY)
└── README.md           # Project documentation
└── requirements.txt
```

## Prerequisites

- **Python 3.9+**
- **Groq API Key** from [Groq Console](https://console.groq.com/)
- **Working Microphone & Speakers** (required for voice capture and local `pyttsx3` playback)
- **PyAudio** (required by `speech_recognition.Microphone()` on most systems)

## Installation

1. **Clone or download the project folder** and navigate into it:

   ```bash
   cd path/to/your/project
   ```

2. **Create and activate a virtual environment** (recommended):

   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Install dependencies:**

   ```bash
   pip install streamlit groq python-dotenv pyttsx3 SpeechRecognition pyaudio
   ```

   > **Note on `pyaudio`:** If `pip install pyaudio` fails, install system audio libraries first (for example, `portaudio19-dev` on Debian/Ubuntu or `portaudio` via Homebrew on macOS) or install a prebuilt wheel on Windows (`pip install pipwin` or download the matching `.whl`).

4. **Configure environment variables:**

   Create a `.env` file in the project root and add your Groq API key:

   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

## Running the Application

Start the Streamlit server (replace `app.py` with your filename if different):

```bash
streamlit run app.py
```

### Usage

1. Open the local URL shown in your terminal (typically `http://localhost:8501`).
2. In the **Controls** sidebar:
   - Toggle **Enable Text to speech** and pick **voice gender** (`girl` or `boy`).
   - Click **Start Conversation** to speak into your microphone, **or** enter text under **Text Input Pannel** and click **Pumpu** to submit.
3. Click **Clear the Conversation** to reset the visible chat messages.

## Notes & Limitations

- **Local Audio & TTS:** `sr.Microphone()` and `pyttsx3` run against the machine hosting the Streamlit process, so voice capture and local speaker playback work best when running locally rather than on a headless remote server.
- **Model & Dependencies:** The app currently targets `openai/gpt-oss-120b` via the Groq client; ensure your Groq account has access to this model or update `MODEL` in the script.
