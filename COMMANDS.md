# 📖 Jarvis Command Reference Guide

## Quick Launch

```powershell
cd c:\KANISH\jarvis
python main.py
```

---

## 🎯 Command Categories

### ⏰ Time & Date Commands

#### English
- "What time is it?"
- "Tell me the time"
- "Current time"
- "What's the date?"
- "Today's date"
- "What day is it?"
- "What's today?"

#### Tamil (தமிழ்)
- "நேரம் என்ன?" (What time is it?)
- "நேரம் சொல்லு" (Tell the time)
- "தேதி என்ன?" (What date?)
- "தேதி சொல்லு" (Tell the date)
- "நாள் என்ன?" (What day?)
- "இன்ன நாள்?" (What day today?)

#### Tanglish
- "Hey, time சொல்லு" (Hey, tell time)
- "date தா" (Give date)
- "நாள் என்ன?" (What day?)

**Response Format:**
```
நேரம்: ஏழு மணி 30 நிமிடம் AM. Time is 07:30 AM.
```

---

### 😂 Joke Commands

#### English
- "Tell me a joke"
- "Make me laugh"
- "Any jokes?"
- "Tell a funny joke"

#### Tamil (தமிழ்)
- "நகை சொல்லு" (Tell a joke)
- "சிரிப்பேன்" (Make me laugh)

#### Tanglish
- "joke சொல்" (Tell joke)
- "தா ஏதாவது funny"

---

### 🌡️ Weather Commands (Setup Required)

#### English
- "What's the weather?"
- "Tell me the temperature"
- "Is it raining?"
- "Weather report"

#### Tamil (தமிழ்)
- "வெப்பநிலை என்ன?" (What's temperature?)
- "வெயில் உண்டா?" (Is there sun?)

**Note:** Requires OpenWeatherMap API key in `.env`

---

### 📰 News Commands (Setup Required)

#### English
- "Tell me the latest news"
- "What's in the news?"
- "Any news?"

#### Tamil (தமிழ்)
- "செய்திகள் சொல்லு" (Tell news)
- "என்ன செய்திகள் இருக்கு?" (What news is there?)

**Note:** Requires NewsAPI key in `.env`

---

### 🔢 Calculator Commands

#### English
- "Calculate 2 plus 2"
- "What is 5 times 3?"
- "Divide 10 by 2"

#### Tamil (தமிழ்)
- "கணக்கிட 2 கூட 2" (Calculate 2 plus 2)

---

### 🔔 Reminder Commands (Coming Soon)

#### English
- "Set a reminder for 5 PM"
- "Remind me to call mom"
- "Set reminder"

#### Tamil (தமிழ்)
- "நினைவூட்டு 5 மணிக்கு" (Remind at 5 PM)

---

### 📝 Note Commands (Coming Soon)

#### English
- "Save a note"
- "Remember this"
- "Make a note"

#### Tamil (தமிழ்)
- "குறிப்பு எழுது" (Write note)
- "இதை நினை" (Remember this)

---

### 🚪 Exit Commands

#### English
- "Exit"
- "Quit"
- "Bye"
- "Goodbye"
- "Exit Jarvis"
- "Bye Jarvis"

#### Tamil (தமிழ்)
- "பை" (Bye)
- "நிறுத்து" (Stop)
- "சென்று விடு" (Go away)
- "விட்டு விடு" (Leave)

#### Tanglish
- "Bye Jarvis"
- "Exit jarvis"

---

## 🌐 Language Detection

Jarvis automatically detects:

| Input Type | Examples | Response |
|-----------|----------|----------|
| Pure English | "What time is it?" | English response |
| Pure Tamil | "நேரம் என்ன?" | Tamil response |
| Tanglish | "Time சொல்லு" | Tanglish response |

---

## 💬 Example Conversations

### Example 1: Morning Greeting
```
You: "Hey Jarvis!"
Jarvis: வணக்கம்! I'm here to help you.

You: "What time is it?"
Jarvis: நேரம்: ஆறு மணி 30 நிமிடம் AM. Time is 06:30 AM.

You: "Tell me a joke"
Jarvis: Why did the Python programmer go broke? Because he lost his cache! 😄

You: "Bye"
Jarvis: விடை! See you later!
```

### Example 2: Tanglish Mode
```
You: "Hey Jarvis, time சொல்லு"
Jarvis: நேரம்: பத்து மணி 15 நிமிடம் AM. Time is 10:15 AM.

You: "date தா"
Jarvis: தேதி: 5 டிசம்பர் 2025. Date is December 05, 2025.

You: "நகை சொல்லு"
Jarvis: AI என்றால் Artificial Ignorance! 😄
```

### Example 3: Multiple Languages
```
You: "Good morning Jarvis!"
Jarvis: வணக்கம்! Good morning to you too!

You: "நாள் என்ன?"
Jarvis: நாள்: வெள்ளி. Today is Friday.

You: "goodbye jarvis"
Jarvis: Thanks for using Jarvis! மீண்டும் சந்திப்போம்!
```

---

## 🎧 Microphone Tips

1. **Speak clearly** - Enunciate each word
2. **Good distance** - 6-12 inches from microphone
3. **Quiet environment** - Reduces background noise
4. **Natural pace** - Don't speak too fast or too slow
5. **Wait for prompt** - Start speaking when you hear "👂 Listening..."

---

## 🔊 Voice Customization

Edit `config/config.py`:

```python
# Voice speed (faster = higher number)
VOICE_RATE = 150      # Default: 150 words/minute

# Volume level
VOICE_VOLUME = 0.9    # Range: 0.0 (silent) to 1.0 (max)
```

---

## 🛠️ Troubleshooting Commands

```powershell
# Test microphone
python -c "import speech_recognition; print('Microphone OK')"

# Test speaker
python -c "import pyttsx3; e = pyttsx3.init(); e.say('Test'); e.runAndWait()"

# Check dependencies
pip list | grep -E "SpeechRecognition|pyttsx3|python-dotenv|requests"

# Reinstall if needed
pip install -r requirements.txt --force-reinstall
```

---

## 📱 Keyboard Shortcuts (In Terminal)

- **Ctrl + C** - Stop Jarvis and exit
- **Ctrl + L** - Clear screen
- **Up Arrow** - Previous command (PowerShell history)

---

## 🎯 Tamil Day Names Reference

| Day | Tamil |
|-----|-------|
| Monday | திங்கள் |
| Tuesday | செவ்வாய் |
| Wednesday | புதன் |
| Thursday | வியாழன் |
| Friday | வெள்ளி |
| Saturday | சனி |
| Sunday | ஞாயிற்று |

---

## 🎯 Tamil Month Names Reference

| Month | Tamil |
|-------|-------|
| January | ஜனவரி |
| February | பிப்பிரவரி |
| March | மார்ச் |
| April | ஏப்ரல் |
| May | மே |
| June | ஜூன் |
| July | ஜூலை |
| August | ஆகஸ்ட் |
| September | செப்டம்பர் |
| October | அக்டோபர் |
| November | நவம்பர் |
| December | டிசம்பர் |

---

## 📚 Tamil Number Reference

| Number | Tamil |
|--------|-------|
| 0 | பூஜ்ஜியம் |
| 1 | ஒன்று |
| 2 | இரண்டு |
| 3 | மூன்று |
| 4 | நான்கு |
| 5 | ஐந்து |
| 6 | ஆறு |
| 7 | ஏழு |
| 8 | எட்டு |
| 9 | ஒன்பது |
| 10 | பத்து |
| 11 | பதினொன்று |
| 12 | பனிரண்டு |

---

## 🌟 Coming Soon Features

- 🎵 Music playback control
- 📅 Calendar integration
- 🔔 Smart reminders
- 📝 Note management
- 🌍 Real-time translation
- 🤖 Advanced AI conversations
- 📊 Data visualization

---

## 📞 Need Help?

1. Check **README.md** for detailed documentation
2. Check **QUICKSTART.md** for setup help
3. Check **config/config.py** for configuration options
4. Review **SETUP_COMPLETE.md** for troubleshooting

---

**Last Updated:** December 5, 2025
**Version:** Jarvis 1.0
**Language Support:** Tamil, English, Tanglish
