# Multimodal LLM Implementation (Streamlit + LangChain + Gemini)

A Streamlit web application demonstrating multimodal querying across **Text**, **Image**, **Audio**, and **Video** using **LangChain** (`langchain-google-genai`), **python-dotenv**, and a Gemini chat model[cite: 5, 6].

---

## Repository Structure

```text
.
├── multimodel.py   # Streamlit UI and multimodal invocation logic
├── image.jpg       # Sample image asset for testing Image mode
├── audio.mp3       # Sample audio asset for testing Audio mode
├── audio2.mp3      # Secondary sample audio asset for testing Audio mode
├── video1.mp4      # Sample video asset for testing Video mode
├── README.md       # Project documentation
└── .env            # Local environment variables (not committed)
```[cite: 5, 6]

---

## Prerequisites & Installation

Install the required packages:

```bash
pip install -U langchain langchain-google-genai python-dotenv streamlit
```[cite: 5, 6]

Create a `.env` file in the project root with your Google API key:

```env
GOOGLE_API_KEY=your_google_api_key_here
```[cite: 6]

---

## Running the App

```bash
streamlit run multimodel.py
```[cite: 6]

From the dropdown (**"Choose the input data type"**), select one of the supported modes[cite: 6]:

- **Text**: Enter a prompt and click **Press** to invoke `model.invoke(text_input)`[cite: 6].
- **Image**: Upload a `.jpg`, `.jpeg`, or `.png` file (e.g., `image.jpg`), enter a question, and send it as a base64 `image_url` payload[cite: 5, 6].
- **Audio**: Upload an `.mp3`, `.wav`, or `.m4a` file (e.g., `audio.mp3` or `audio2.mp3`), enter a question, and send it as a base64 `media` payload[cite: 5, 6].
- **Video**: Upload an `.mp4`, `.mov`, or `.avi` file (e.g., `video1.mp4`), enter a question, and send it as a base64 `media` payload[cite: 5, 6].

---

## Implementation Notes & Bugs to Watch

- **Model identifier**: `multimodel.py` currently instantiates `ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.2)`[cite: 6]. Verify that this model ID is available on your API key/region, or swap it to a supported Gemini model name if you get a 404/model error.
- **Image upload guard**: In the `Image` branch, `image_input.read()` is called before checking whether `image_input` is `None`, which raises an `AttributeError` if **Press** is clicked without a file.
- **Audio widget**: The `Audio` branch calls `st.audio_input(audio_input)` rather than `st.audio(audio_input)`, which is intended for recording microphone input rather than playing back an uploaded file.
- **Response rendering**: `Text` and `Image` render `response.content` directly, whereas `Audio` and `Video` index `response.content[0]["text"]`[cite: 6]. Depending on the LangChain/Gemini version, `response.content` can be either a plain string or a list of content blocks, so guard both cases before indexing.
- **Large media files**: Base64-encoding audio/video directly in memory works for short sample clips (`audio.mp3`, `video1.mp4`), but larger files are better handled via a file/upload API or size checks[cite: 5, 6].
