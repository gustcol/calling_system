# 📞 Automated Phone Calling System

> A beginner-friendly automated calling system that makes scheduled phone calls using Python and Twilio

## 📋 Table of Contents

1. [What This Does](#what-this-does)
2. [How It Works - Simple Explanation](#how-it-works---simple-explanation)
3. [Visual Process Flow](#visual-process-flow)
4. [Requirements](#requirements)
5. [Step-by-Step Setup Guide](#step-by-step-setup-guide)
6. [Configuration](#configuration)
7. [Running the Program](#running-the-program)
8. [Understanding the Code](#understanding-the-code)
9. [Troubleshooting](#troubleshooting)
10. [Safety & Legal](#safety--legal)
11. [Costs](#costs)
12. [FAQ](#faq)

---

## 🎯 What This Does

This program is like having a personal assistant that:
- **Makes phone calls automatically** at scheduled times (every hour)
- **Delivers a voice message** when someone answers
- **Respects time boundaries** (won't call at night)
- **Keeps detailed logs** of all activities
- **Has safety limits** to prevent too many calls

### Real-World Use Cases:
- 💊 Medication reminders for elderly parents
- 📅 Appointment reminders for clients
- ⏰ Wake-up calls
- 🔔 Regular check-ins with family members
- 📢 Business announcement

---

## 🔄 How It Works - Simple Explanation

Think of this system like a **smart alarm clock that makes phone calls**:

1. **You set it up once** with phone numbers and messages
2. **It wakes up every hour** and checks if it should make a call
3. **If it's a good time**, it dials the number
4. **It speaks your message** when someone answers
5. **It goes back to sleep** until the next hour
6. **It keeps a diary** of everything it does

---

## 📊 Visual Process Flow

### Main Process Flowchart

```mermaid
flowchart TD
    Start([System Starts]) --> LoadConfig[Load Settings from .env]
    LoadConfig --> ConnectTwilio[Connect to Twilio Service]
    
    ConnectTwilio -->|Success| SetupSchedule[Setup Hourly Schedule]
    ConnectTwilio -->|Fail| ShowError[Show Error & Exit]
    
    SetupSchedule --> MainLoop{Main Loop Running}
    
    MainLoop -->|Every Hour| CheckTime{Is it time to call?}
    
    CheckTime -->|Check 1| IsBusinessHours{Between 9 AM - 8 PM?}
    IsBusinessHours -->|No| Wait[Skip This Hour]
    IsBusinessHours -->|Yes| CheckDay
    
    CheckDay{Is it a weekday?}
    CheckDay -->|No| Wait
    CheckDay -->|Yes| CheckLimit
    
    CheckLimit{Under daily limit?}
    CheckLimit -->|No| Wait
    CheckLimit -->|Yes| MakeCall[Make Phone Call]
    
    MakeCall --> DialNumber[Dial Target Number]
    DialNumber --> PersonAnswers{Person Answers?}
    
    PersonAnswers -->|Yes| PlayMessage[Play Voice Message]
    PersonAnswers -->|No| LogMissed[Log as Missed]
    
    PlayMessage --> LogSuccess[Log Successful Call]
    
    LogSuccess --> UpdateCounter[Update Call Counter]
    LogMissed --> UpdateCounter
    
    UpdateCounter --> Wait
    Wait --> Sleep[Wait 30 seconds]
    Sleep --> MainLoop
    
    MainLoop -->|Midnight| ResetCounter[Reset Daily Counter]
    ResetCounter --> MainLoop
    
    MainLoop -->|Ctrl+C Pressed| End([System Stops])
    
    style Start fill:#90EE90
    style End fill:#FFB6C1
    style MakeCall fill:#87CEEB
    style ShowError fill:#FF6B6B
```

### Call Decision Process

```mermaid
flowchart LR
    subgraph "Every Hour: Should I Call?"
        Q1[Current Time?] -->|9 AM - 8 PM| Q2[What Day?]
        Q1 -->|Outside Hours| No[❌ Don't Call]
        Q2 -->|Monday-Saturday| Q3[Calls Today?]
        Q2 -->|Sunday| No
        Q3 -->|Under 10| Yes[✅ Make Call]
        Q3 -->|10 or more| No
    end
```

### System Components

```mermaid
graph TB
    subgraph "Your Computer"
        Python[Python Program<br/>auto_caller.py]
        ENV[Settings File<br/>.env]
        Logs[Log Files<br/>📁 logs/]
    end
    
    subgraph "Internet"
        Twilio[Twilio Service<br/>☁️ Cloud]
    end
    
    subgraph "Phone Network"
        Target[Target Phone<br/>📱]
    end
    
    Python -->|Reads| ENV
    Python -->|Writes| Logs
    Python -->|API Call| Twilio
    Twilio -->|Voice Call| Target
    
    style Python fill:#FFE4B5
    style Twilio fill:#E6E6FA
    style Target fill:#98FB98
```

---

## 📦 Requirements

### What You Need:

1. **A Computer** (Windows, Mac, or Linux)
2. **Internet Connection**
3. **Python 3.7 or newer** ([Download here](https://www.python.org/downloads/))
4. **A Twilio Account** (Free trial available)
5. **A Phone Number to Call**
6. **About 30 minutes** for setup

### Technical Requirements:
```
- Python 3.7+
- pip (Python package manager)
- Internet connection
- Text editor (like Notepad++ or VS Code)
- Command line access
```

---

## 🚀 Step-by-Step Setup Guide

### Step 1: Install Python

1. **Check if Python is installed:**
   ```bash
   python --version
   ```
   If you see a version number (like `Python 3.9.0`), skip to Step 2.

2. **If not installed:**
   - Go to [python.org](https://www.python.org/downloads/)
   - Download the installer for your system
   - Run the installer
   - ✅ **IMPORTANT**: Check "Add Python to PATH"
   - Click "Install Now"

### Step 2: Create Project Folder

1. **Create a new folder** on your Desktop called `PhoneCaller`
2. **Open Command Prompt/Terminal**:
   - Windows: Press `Win+R`, type `cmd`, press Enter
   - Mac: Press `Cmd+Space`, type `terminal`, press Enter
3. **Navigate to your folder:**
   ```bash
   cd Desktop/PhoneCaller
   ```

### Step 3: Install Required Libraries

Copy and paste this command:
```bash
pip install twilio schedule python-dotenv
```

What this installs:
- `twilio` - Allows us to make phone calls
- `schedule` - Helps us run tasks at specific times
- `python-dotenv` - Keeps our passwords secure

### Step 4: Create a Twilio Account

1. **Go to** [twilio.com/try-twilio](https://www.twilio.com/try-twilio)
2. **Sign up** for a free account (no credit card needed initially)
3. **Verify your email** address
4. **Verify your phone number** (for security)

### Step 5: Get Your Twilio Credentials

1. **Log into** [Twilio Console](https://console.twilio.com)
2. **Find and copy these items:**
   
   📋 **Account SID** (looks like: ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx)
   - Found on your dashboard
   - This is like your username
   
   🔑 **Auth Token** (looks like: xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx)
   - Found on your dashboard (click to reveal)
   - This is like your password - keep it secret!
   
   📞 **Phone Number**
   - Go to Phone Numbers → Manage → Buy a Number
   - Choose a number (costs ~$1/month)
   - Copy it (like: +12025551234)

### Step 6: Create Configuration File

1. **Create a new file** called `.env` (yes, it starts with a dot!)
2. **Copy this template:**
```env
# Twilio Credentials (from your Twilio Dashboard)
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Phone Numbers (include country code)
TWILIO_PHONE_NUMBER=+12025551234
TARGET_PHONE_NUMBER=+19175551234
```
3. **Replace** the xxxxx with your actual credentials
4. **Save** the file

### Step 7: Copy the Python Script

1. **Create a new file** called `auto_caller.py`
2. **Copy the Python code** from above into this file
3. **Save** the file

---

## ⚙️ Configuration

### Basic Settings (in the Python file)

```python
# When to call (24-hour format)
self.start_hour = 9   # 9:00 AM
self.end_hour = 20    # 8:00 PM

# How many calls per day maximum
self.max_calls_per_day = 10

# Days NOT to call (0=Mon, 1=Tue... 6=Sun)
self.no_call_days = [6]  # Don't call on Sunday

# What to say in the call
self.call_message = "Hello! This is your reminder!"
```

### Advanced Settings

To call at specific times instead of every hour:
```python
# Replace this line:
schedule.every().hour.do(self.make_phone_call)

# With specific times:
schedule.every().day.at("09:00").do(self.make_phone_call)
schedule.every().day.at("14:00").do(self.make_phone_call)
schedule.every().day.at("19:00").do(self.make_phone_call)
```

---

## ▶️ Running the Program

### Starting the System

1. **Open Terminal/Command Prompt**
2. **Navigate to your project folder:**
   ```bash
   cd Desktop/PhoneCaller
   ```
3. **Run the program:**
   ```bash
   python auto_caller.py
   ```
4. **You should see:**
   ```
   ╔═══════════════════════════════════════════════╗
   ║     AUTOMATED PHONE CALLING SYSTEM v1.0      ║
   ║         Powered by Twilio & Python            ║
   ╚═══════════════════════════════════════════════╝
   
   ✅ Successfully connected to Twilio!
   🚀 Starting Automated Phone Calling System
   ```

### Stopping the System

- Press `Ctrl+C` to stop the program
- You'll see: `👋 Stopping system - Goodbye!`

### Running in Background (Advanced)

**Windows:**
```bash
pythonw auto_caller.py
```

**Mac/Linux:**
```bash
nohup python auto_caller.py &
```

---

## 📖 Understanding the Code

### Key Concepts Explained

#### 1. **Classes** (like `AutomatedPhoneCaller`)
Think of a class like a **blueprint for a machine**. Just like a blueprint shows how to build many identical machines, a class shows how to create objects that do specific tasks.

#### 2. **Functions** (like `make_phone_call()`)
Functions are like **recipes**. They have:
- A name (what to cook)
- Instructions (how to cook it)
- Result (the finished dish)

#### 3. **Variables** (like `self.calls_made_today`)
Variables are like **boxes** that store information. We can:
- Put things in them
- Check what's inside
- Change what's inside

#### 4. **Loops** (like `while True:`)
Loops are like **hamster wheels** - they keep going round and round until we tell them to stop.

#### 5. **If Statements** (like `if current_hour < self.start_hour:`)
These are like **traffic lights**:
- Green (True): Go ahead and do something
- Red (False): Stop and skip this part

---

## 🔧 Troubleshooting

### Common Problems and Solutions

#### Problem: "Command not found: python"
**Solution:** Python isn't installed or not in PATH
- Try `python3` instead of `python`
- Reinstall Python with "Add to PATH" checked

#### Problem: "Module not found: twilio"
**Solution:** Libraries aren't installed
```bash
pip install twilio schedule python-dotenv
```

#### Problem: "Authentication Error"
**Solution:** Check your credentials in `.env`:
- No spaces around the `=` sign
- No quotes around values
- Correct Account SID and Auth Token

#### Problem: "Phone doesn't ring"
**Solution:** Check:
- Phone number format (+1234567890)
- Twilio account has credit
- Target phone isn't blocking unknown numbers
- You're calling during allowed hours (9 AM - 8 PM)

#### Problem: "Program stops immediately"
**Solution:** Check the log files in `logs/` folder for error messages

### Debug Mode

Add this line after creating the caller to see more details:
```python
caller.logger.setLevel(logging.DEBUG)
```

---

## ⚖️ Safety & Legal

### Important Guidelines

1. **Get Permission** 
   - Always get consent before calling someone automatically
   - Explain what the calls are for

2. **Respect Privacy**
   - Don't share phone numbers
   - Keep logs secure
   - Delete old logs regularly

3. **Follow Laws**
   - Check local telemarketing laws
   - Respect Do Not Call lists
   - Business calls may have restrictions

4. **Be Considerate**
   - Don't call too early or too late
   - Limit number of calls
   - Provide opt-out option

### Adding an Opt-Out

To let people stop receiving calls, add:
```python
# In your message
self.call_message = "This is your reminder. Reply STOP to opt out."

# Check for STOP messages (requires webhook setup)
```

---

## 💰 Costs

### Twilio Pricing (as of 2024)

| Item | Cost |
|------|------|
| Phone Number | ~$1.15/month |
| Outgoing Call | ~$0.013/minute |
| Trial Credit | $15 free |

### Example Monthly Costs
- 30 calls × 1 minute each = $0.39
- Phone number rental = $1.15
- **Total: ~$1.54/month**

### Tips to Save Money
1. Keep calls short (under 1 minute)
2. Use trial credit first
3. Only call when necessary
4. Set daily limits

---

## ❓ FAQ

### Q: Can I call multiple people?
**A:** Yes! You can modify the code to loop through a list of numbers:
```python
phone_numbers = ["+1234567890", "+0987654321"]
for number in phone_numbers:
    self.target_phone = number
    self.make_phone_call()
```

### Q: Can I send text messages instead?
**A:** Yes! Twilio supports SMS. Replace the call code with:
```python
message = self.client.messages.create(
    body="Your reminder message",
    from_=self.twilio_phone,
    to=self.target_phone
)
```

### Q: Can I schedule specific times instead of every hour?
**A:** Yes! See the Advanced Settings section above.

### Q: How do I know if someone answered?
**A:** Check the logs in the `logs/` folder. Twilio also has a web dashboard showing call status.

### Q: Can this run on a Raspberry Pi?
**A:** Yes! This works perfectly on Raspberry Pi with Python installed.

### Q: What if my computer turns off?
**A:** The program stops. Consider:
- Using a cloud service (AWS, Heroku)
- Running on a Raspberry Pi
- Using a always-on computer

### Q: Can I change the voice?
**A:** Yes! In the TwiML, change:
```xml
<Say voice="alice" language="en-US">
```
Options: alice, man, woman, amazon-polly voices

### Q: Is this legal?
**A:** Generally yes for personal use, but:
- Always get consent
- Check local laws for business use
- Don't use for spam or harassment

---

## 📚 Additional Resources

- [Twilio Documentation](https://www.twilio.com/docs)
- [Python Schedule Library](https://schedule.readthedocs.io/)
- [Python for Beginners](https://www.python.org/about/gettingstarted/)
- [Understanding APIs](https://www.freecodecamp.org/news/what-is-an-api-in-english-please-b880a3214a82/)

---

## 🤝 Support

If you need help:
1. Check the Troubleshooting section
2. Look at the log files
3. Google the error message
4. Ask on [Stack Overflow](https://stackoverflow.com)
5. Check [Twilio Support](https://support.twilio.com)

---

## 📄 License

This project is open source and available for personal and educational use.

---

**Remember:** This tool is powerful. Use it responsibly and always with permission! 🙏
