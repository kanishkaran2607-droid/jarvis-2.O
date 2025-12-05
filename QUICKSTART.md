# 🚀 Quick Start Guide for Jarvis

## First Time Setup

### Step 1: Install Python Packages

Open PowerShell in the jarvis directory and run:

```powershell
pip install -r requirements.txt
```

### Step 2: Test Installation

Verify all imports work:

```powershell
python -c "import speech_recognition; import pyttsx3; print('✓ Dependencies installed!')"
```

### Step 3: Run Jarvis

Start the assistant:

```powershell
python main.py
```

## First Interaction

When Jarvis starts, it will:
1. 🎙️ Play a greeting in Tanglish
2. 👂 Listen for your voice command
3. 🧠 Process what you said
4. 🔊 Respond back in voice

## Simple Commands to Try

### English
- "What time is it?"
- "Tell me today's date"
- "Tell me a joke"

### Tamil
- "நேரம் என்ன?" (What time?)
- "தேதி சொல்லு" (Tell date)

### Tanglish
- "Hey, time சொல்லு" (Hey, tell the time)

## Microphone Setup

If you have issues with audio:

1. Check Windows sound settings:
   - Right-click speaker icon
   - Select "Open Sound settings"
   - Verify microphone is enabled

2. Test microphone:
   ```powershell
   python -c "import speech_recognition as sr; mic = sr.Microphone(); print('Microphone OK')"
   ```

## Fixing Common Issues

### Issue: "No module named 'speech_recognition'"
**Solution:**
```powershell
pip install SpeechRecognition
```

### Issue: "Microphone not found"
**Solution:**
```powershell
python -c "import speech_recognition as sr; print(sr.Microphone.list_microphone_indexes())"
```
Then update `MICROPHONE_INDEX` in `config/config.py`

### Issue: PyAudio installation fails
**Solution:**
```powershell
pip install pipwin
pipwin install pyaudio
```

### Issue: No sound from speakers
**Solution:**
- Check system volume
- Ensure sound drivers are updated
- Try updating pyttsx3: `pip install --upgrade pyttsx3`

## Tips & Tricks

### 1. Control Speed and Volume
Edit `config/config.py`:
```python
VOICE_RATE = 150      # Increase for faster speech
VOICE_VOLUME = 0.9    # Decrease for quieter audio
```

### 2. Add API Keys
1. Get API keys from:
   - OpenWeatherMap.org (for weather)
   - NewsAPI.org (for news)
   - Google Cloud Console (for advanced features)

2. Update `.env` file:
   ```
   WEATHER_API_KEY=your_key_here
   NEWS_API_KEY=your_key_here
   ```

### 3. Create Custom Commands
Edit `src/commands.py` and add:
```python
def your_feature(self) -> str:
    return "Your response"
```

### 4. Test Without Audio
For development/testing, modify `src/jarvis.py`:
```python
# Comment out this line temporarily:
# self.engine.runAndWait()
```

## Useful Commands

| Command | Function |
|---------|----------|
| "time" | Tell current time |
| "date" | Show today's date |
| "day" | What day is it? |
| "joke" | Tell a joke |
| "weather" | Check weather |
| "news" | Get latest news |
| "exit" / "bye" | Quit Jarvis |

## Tamil Number Words (for reference)

```
0 = பூஜ்ஜியம்    5 = ஐந்து      10 = பத்து
1 = ஒன்று       6 = ஆறு       11 = பதினொன்று
2 = இரண்டு      7 = ஏழு       12 = பனிரண்டு
3 = மூன்று      8 = எட்டு
4 = நான்கு      9 = ஒன்பது
```

## Next Steps

1. ✅ Run `python main.py`
2. 📖 Read full README.md
3. 🔧 Customize `config/config.py`
4. 🧠 Extend with custom commands
5. 🚀 Build amazing features!

---

**Stuck?** Check the error message in the terminal and search for solutions in README.md

Happy coding! 🎉
