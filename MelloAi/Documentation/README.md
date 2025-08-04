# MelloAi - Your Emotionally Intelligent Chat Companion 🤖

MelloAi is a web-based chatbot that combines emotional intelligence with engaging conversation. It understands your feelings, responds with empathy, and keeps the interaction fun and dynamic.

## 🌟 Features

- **Emotional Intelligence**: Detects and responds to your emotions in real-time
- **Interactive Games**: Play an animal guessing game when you're bored
- **Mood Enhancement**: 
  - Tells jokes when you're angry
  - Plays music when you're sad
  - Provides stress relief tips when you're stressed
- **Natural Conversation**: Maintains context and remembers your name
- **Beautiful UI**: Modern, responsive design with emotion emojis

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Node.js 14+
- npm or yarn
- Ollama (for running Llama2 locally)


### Step 1: Install Ollama and Llama2
1. Download and install Ollama from [ollama.ai](https://ollama.ai)
2. Open your terminal and run: 

	ollama run llama2
   
   This will download and start the Llama2 model locally. Keep this running in a separate terminal window.


### Step 2: Backend Setup
1. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv venv
   # On Windows
   .\venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `static` folder in the root directory and add your music files:
   ```bash
   mkdir static
   # Add your MP3 files to the static folder
   ```

4. Start the backend server:
   ```bash
   python server.py
   ```
   The server will run on http://localhost:8000

### Step 4: Frontend Setup
1. Install dependencies:
   ```bash
   npm install
   ```

2. Start the development server:
   ```bash
   npm run dev
   ```
   The app will open in your browser at http://localhost:5173 (Vite's default port)

## 💡 How to Use

1. **Start a Conversation**: Click "Start Chatting with MelloAi" on the landing page
2. **Introduce Yourself**: Tell MelloAi your name
3. **Express Yourself**: Chat naturally - MelloAi will detect your emotions and respond accordingly
4. **Try the Features**:
   - When bored: Play the animal guessing game
   - When angry: Get a joke to lighten the mood
   - When sad: Listen to uplifting music
   - When stressed: Receive helpful stress relief tips

## 🛠️ Technical Details

- **Frontend**: 
  - React.js with TypeScript
  - Vite for build tooling
  - Modern CSS for styling
  - Emotion-based UI components

- **Backend**: 
  - FastAPI (Python)
  - Uvicorn ASGI server
  - Session-based state management
  - Static file serving

- **AI Components**:
  - Llama2 model via Ollama
  - Custom emotion analysis
  - Natural language processing
  - Context-aware responses

## 🔧 Troubleshooting

1. **Ollama Issues**:
   - Ensure Ollama is running before starting the server
   - Check if Llama2 model is properly downloaded
   - Verify Ollama is accessible at default port

2. **Server Issues**:
   - Check if port 8000 is available
   - Verify all Python dependencies are installed
   - Ensure virtual environment is activated

3. **Frontend Issues**:
   - Clear npm cache if dependencies fail to install
   - Check Node.js version compatibility
   - Verify Vite configuration

## 📝 License

[Your License Information]

## 👥 Contributing

[Your Contributing Guidelines]
