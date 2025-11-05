# Process Flowcharts - Visual Guide

## 🔄 Main System Flow

```mermaid
flowchart TD
    Start([User Starts Program]) --> LoadEnv[Load Settings from .env file]
    
    LoadEnv --> CheckCreds{Are credentials valid?}
    CheckCreds -->|No| Error1[Show Error Message]
    Error1 --> Exit1([Exit Program])
    
    CheckCreds -->|Yes| Connect[Connect to Twilio Service]
    
    Connect --> Success{Connected Successfully?}
    Success -->|No| Error2[Connection Error]
    Error2 --> Exit2([Exit Program])
    
    Success -->|Yes| Schedule[Setup Hourly Schedule]
    
    Schedule --> FirstCall[Make First Call Immediately]
    
    FirstCall --> MainLoop{Main Loop<br/>Check Every 30 Seconds}
    
    MainLoop -->|Every Hour| TimeCheck{Is it time<br/>for a call?}
    
    TimeCheck -->|Yes| CallProcess[Start Call Process]
    TimeCheck -->|No| Wait
    
    CallProcess --> CheckRules{Check All Rules:<br/>- Time OK?<br/>- Day OK?<br/>- Under Limit?}
    
    CheckRules -->|All Pass| MakeCall[📞 Make Phone Call]
    CheckRules -->|Any Fail| SkipCall[Skip This Hour]
    
    MakeCall --> UpdateLog[Write to Log File]
    SkipCall --> UpdateLog
    
    UpdateLog --> Wait[Wait 30 Seconds]
    
    Wait --> MainLoop
    
    MainLoop -->|Midnight| Reset[Reset Daily Counter]
    Reset --> MainLoop
    
    MainLoop -->|User Presses<br/>Ctrl+C| Shutdown[Save Logs & Cleanup]
    Shutdown --> Exit3([Program Ends])
    
    style Start fill:#90EE90
    style Exit1 fill:#FFB6C1
    style Exit2 fill:#FFB6C1
    style Exit3 fill:#FFB6C1
    style MakeCall fill:#87CEEB,stroke:#333,stroke-width:3px
```

## 📞 Call Decision Tree

```mermaid
flowchart LR
    Start([Every Hour]) --> Q1{What time is it?}
    
    Q1 -->|Before 9 AM| TooEarly[❌ Too Early<br/>Don't Call]
    Q1 -->|9 AM - 8 PM| Q2{What day is it?}
    Q1 -->|After 8 PM| TooLate[❌ Too Late<br/>Don't Call]
    
    Q2 -->|Monday-Saturday| Q3{How many calls<br/>made today?}
    Q2 -->|Sunday| Weekend[❌ It's Sunday<br/>Don't Call]
    
    Q3 -->|Less than 10| MakeCall[✅ All Checks Pass<br/>MAKE THE CALL]
    Q3 -->|10 or more| Limit[❌ Daily Limit<br/>Reached]
    
    style MakeCall fill:#90EE90,stroke:#333,stroke-width:3px
    style TooEarly fill:#FFB6C1
    style TooLate fill:#FFB6C1
    style Weekend fill:#FFB6C1
    style Limit fill:#FFB6C1
```

## 🏗️ System Architecture

```mermaid
graph TB
    subgraph "Your Computer 💻"
        Python[Python Script<br/>auto_caller.py]
        Config[Configuration<br/>.env file]
        Logs[Log Files<br/>📁 /logs/]
        
        Python --> |Reads| Config
        Python --> |Writes| Logs
    end
    
    subgraph "Internet Cloud ☁️"
        API[Twilio API<br/>Cloud Service]
    end
    
    subgraph "Phone Network 📡"
        Tower[Cell Tower]
        Phone[Target Phone 📱]
        
        Tower --> |Rings| Phone
    end
    
    Python --> |HTTPS Request| API
    API --> |Voice Call| Tower
    
    style Python fill:#FFE4B5
    style API fill:#E6E6FA
    style Phone fill:#98FB98
```

## ⚙️ Setup Process

```mermaid
flowchart TD
    Start([Begin Setup]) --> Step1[Install Python 3.7+]
    
    Step1 --> Step2[Create Project Folder]
    
    Step2 --> Step3[Install Libraries<br/>pip install twilio schedule python-dotenv]
    
    Step3 --> Step4[Create Twilio Account]
    
    Step4 --> Step5[Get Twilio Credentials<br/>- Account SID<br/>- Auth Token<br/>- Phone Number]
    
    Step5 --> Step6[Create .env File]
    
    Step6 --> Step7[Add Credentials to .env]
    
    Step7 --> Step8[Copy Python Script]
    
    Step8 --> Test{Run test_setup.py}
    
    Test -->|All Pass| Ready[✅ Ready to Run!<br/>python auto_caller.py]
    Test -->|Some Fail| Fix[Fix Issues]
    Fix --> Test
    
    style Start fill:#90EE90
    style Ready fill:#87CEEB,stroke:#333,stroke-width:3px
```

## 📊 Data Flow

```mermaid
sequenceDiagram
    participant U as User
    participant P as Python Script
    participant T as Twilio API
    participant Ph as Phone
    
    U->>P: Start Program
    P->>P: Load Configuration
    P->>T: Authenticate
    T-->>P: Auth Success
    
    loop Every Hour
        P->>P: Check Rules
        alt All Rules Pass
            P->>T: Request Call
            T->>Ph: Make Voice Call
            Ph-->>T: Call Status
            T-->>P: Status Update
            P->>P: Log Result
        else Rules Fail
            P->>P: Skip & Log
        end
    end
    
    U->>P: Stop (Ctrl+C)
    P->>P: Save & Exit
```

## 🎯 State Machine

```mermaid
stateDiagram-v2
    [*] --> Initializing: Program Starts
    
    Initializing --> Connecting: Load Config
    
    Connecting --> Running: Success
    Connecting --> Error: Failed
    
    Running --> Checking: Every Hour
    
    Checking --> Calling: Rules Pass
    Checking --> Waiting: Rules Fail
    
    Calling --> Logging: Call Complete
    
    Logging --> Waiting: Update Stats
    
    Waiting --> Running: Continue
    
    Running --> Stopping: User Interrupt
    
    Stopping --> [*]: Program Ends
    
    Error --> [*]: Exit
```

## 📈 Call Statistics Flow

```mermaid
flowchart LR
    subgraph "Counters"
        Daily[Daily Counter<br/>0-10 calls]
        Total[Total Counter<br/>Unlimited]
    end
    
    subgraph "Events"
        Call[Make Call]
        Midnight[Midnight Reset]
    end
    
    Call --> |+1| Daily
    Call --> |+1| Total
    Midnight --> |Reset to 0| Daily
    
    Daily --> |Check| Limit{Under 10?}
    Limit -->|Yes| Allow[Allow Call]
    Limit -->|No| Block[Block Call]
```

## 🔒 Security Flow

```mermaid
flowchart TD
    Creds[Twilio Credentials] --> Env[.env File]
    
    Env --> |Never| Git[❌ Don't Upload to Git]
    Env --> |Never| Share[❌ Don't Share]
    
    Env --> |Always| Local[✅ Keep Local Only]
    Env --> |Always| Secure[✅ Keep Secret]
    
    Python[Python Script] --> |Reads| Env
    
    Python --> |Uses| API[Twilio API]
    
    API --> |Encrypted| HTTPS[HTTPS Connection]
    
    style Git fill:#FFB6C1
    style Share fill:#FFB6C1
    style Local fill:#90EE90
    style Secure fill:#90EE90
```

## 📝 Notes for Beginners

### How to Read These Flowcharts:

1. **Shapes Mean Different Things:**
   - `[Rectangle]` = Process/Action
   - `{Diamond}` = Decision/Question
   - `([Rounded])` = Start/End
   - `[(Database)]` = Data Storage

2. **Arrows Show Direction:**
   - Follow the arrows to see the flow
   - `-->` means "then" or "goes to"
   - `|Text|` explains what happens

3. **Colors Have Meaning:**
   - 🟢 Green = Good/Success
   - 🔴 Red = Error/Stop
   - 🔵 Blue = Important Process
   - 🟡 Yellow = Warning/Caution

4. **Read Top to Bottom:**
   - Start at the top
   - Follow the path down
   - Multiple paths mean choices

### Quick Reference:

- **Main Loop**: Runs forever until you stop it
- **Every Hour**: Checks if it should make a call
- **Rules**: Time, day, and limit checks
- **Logging**: Keeps record of everything
- **Safety**: Multiple checks prevent problems
