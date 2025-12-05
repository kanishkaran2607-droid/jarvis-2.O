# 🤖 JARVIS - AI Voice Assistant

An intelligent Python-powered voice assistant named **Jarvis** that understands and responds in **Tanglish** (Tamil + English mixed language).

## Features

✨ **Tanglish Support**: Seamlessly handles Tamil, English, and mixed Tanglish language
🎤 **Voice Input**: Listen to user commands via microphone
🔊 **Voice Output**: Respond with synthesized speech in Tanglish
⏰ **Smart Commands**: Time, date, weather, news, jokes, and more
📱 **Easy Integration**: Simple Python API for extending functionality
🌍 **Multi-language**: Detect and respond in Tamil or English automatically

## Project Structure

```
jarvis/
├── main.py                 # Main entry point
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (API keys)
├── config/
│   └── config.py          # Configuration settings
└── src/
    ├── jarvis.py          # Main Jarvis assistant class
    ├── tanglish_handler.py # Language detection and processing
    └── commands.py        # Command handlers
```

## Installation

1. **Clone or navigate to the project directory**
   ```bash
   cd c:\KANISH\jarvis
   ```

2. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up API keys (optional)**
   - Edit `.env` file and add your API keys:
     - Weather API key (OpenWeatherMap)
     - News API key (NewsAPI)
     - Google Cloud API key

4. **Install system dependencies** (for audio on Windows)
   - PyAudio requires Visual C++ build tools
   - Download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/

## Usage

### Run Jarvis

```bash
python main.py
```

### Example Commands

**English Commands:**
- "What time is it?"
- "Tell me the date"
- "Tell me a joke"
- "What's today?"

**Tamil Commands:**
- "நேரம் என்ன?" (What time is it?)
- "தேதி சொல்லு" (Tell me the date)
- "நாள் என்ன?" (What day is it?)
- "நகை சொல்லு" (Tell me a joke)

**Tanglish Commands:**
- "Hey Jarvis, என்ன செய்யறே?" (Hey Jarvis, what are you doing?)
- "Give me today's weather"
- "சொல் ஏதாவது செய்திகள்" (Tell some news)

**Exit Commands:**
- "bye"
- "exit"
- "quit"
- "பை" (bye in Tamil)
- "நிறுத்து" (stop in Tamil)

## Configuration

Edit `config/config.py` to customize:
- Voice rate and volume
- Default language (Tanglish, Tamil, or English)
- Microphone settings
- Feature toggles

## Dependencies

- **SpeechRecognition**: Audio input and speech-to-text
- **pyttsx3**: Text-to-speech synthesis
- **python-dotenv**: Environment variable management
- **PyAudio**: Audio device management
- **requests**: HTTP requests for APIs

## Supported Languages

- **Tamil (தமிழ்)**: Full Tamil text input and response
- **English**: Full English text input and response
- **Tanglish**: Mixed Tamil-English communication

## Language Detection

Jarvis automatically detects:
- Pure Tamil input
- Pure English input
- Mixed Tanglish input
- Responds in the same language mix

## API Integrations (Optional)

### Weather API
- Get current weather and temperature
- Requires: OpenWeatherMap API key

### News API
- Fetch latest news articles
- Requires: NewsAPI key

### Google Cloud Speech
- Enhanced speech recognition
- Requires: Google Cloud API credentials

## Extending Jarvis

### Add New Commands

Edit `src/commands.py` and add to the `CommandHandler` class:

```python
def your_command(self) -> str:
    """Your custom command"""
    return "Response in Tanglish"
```

### Add New Tanglish Phrases

Edit `src/tanglish_handler.py` and update the dictionaries:

```python
self.tamil_to_english = {
    'தமிழ்_word': 'english_word',
}
```

## Troubleshooting

### Microphone Issues
- Check if microphone is connected
- Run Windows audio troubleshooter
- Try different microphone in `config.py`

### Speech Recognition Errors
- Ensure internet connection (for Google Speech API)
- Check microphone quality
- Adjust `LISTEN_TIMEOUT` in config

### Audio Output Issues
- Check system volume
- Install latest pyttsx3: `pip install --upgrade pyttsx3`

### Missing Audio Library
- Install PyAudio: `pip install pipwin`
- Then: `pipwin install pyaudio`

## Future Enhancements

- 🧠 Integration with advanced AI models (GPT, etc.)
- 🎵 Music playback control
- 📅 Calendar and reminder system
- 🌐 Real-time translation
- 📊 Data visualization and charts
- 🤖 Machine learning for better language understanding

## License

This project is open source. Feel free to modify and distribute.

## Author

Created with ❤️ for Tamil-speaking Python developers

---

**Need Help?**
- Check the config files
- Enable DEBUG_MODE in `.env`
- Review the main.py for error messages
- Test with simple English commands first

Enjoy using **Jarvis**! 🚀
