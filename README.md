# 🤖 AI Meeting Intelligence

> Never scramble to take meeting notes again.

A clean, full-stack web application that hops into video calls, transcribes conversations live, and packages everything into clean Minutes of Meeting (MoM)—complete with key decisions, topic breakdowns, and assigned action items.

---

## 💡 Why I Built This

During fast-paced team discussions or project check-ins, it's almost impossible to stay 100% engaged while simultaneously jotting down notes, tracking decisions, and assigning follow-up tasks. 

I built **AI Meeting Intelligence** to bridge that gap: a lightweight, real-time meeting companion that listens in the background, organizes raw conversation into structured insights, and lets you download a ready-to-share PDF report the second your call wraps up.

---

## ✨ What It Does

- 📹 **Live Meeting Sandbox:** Embeds real-time WebRTC video calls directly inside the dashboard.
- ⚡ **One-Click AI Assistant:** Deploy an autonomous recording bot into the call and recall it whenever you're done.
- 📝 **Automated MoM Generation:** Instantly breaks down the call into an Executive Summary, Key Discussion Topics, and a prioritized Action Items table.
- 📂 **Persistent Session History:** Accidentally refreshed or closed the popup? No problem—your latest summary stays saved in browser storage.
- 📄 **Flexible Exports:** Copy raw Markdown directly to your clipboard or generate a cleanly formatted PDF document in one click.

---

## 🛠️ The Tech Stack

- **Backend:** Python, FastAPI, Asyncio, Uvicorn
- **Frontend:** HTML5, Modern JavaScript (ES6+), Tailwind CSS
- **Integrations & Libraries:** Daily.co (WebRTC), Deepgram (Nova-2 Speech-to-Text), OpenAI API, html2pdf.js

---

## 🚀 Running It Locally

### 1. Prerequisites
- Python 3.8+ installed on your machine.
- A modern web browser.

### 2. Clone the repository
```bash
git clone [https://github.com/YOUR-USERNAME/ai-meeting-intelligence.git](https://github.com/YOUR-USERNAME/ai-meeting-intelligence.git)
cd ai-meeting-intelligence
```
### 2. Set up a virtual environment

```bash
# On macOS/Linux:
python3 -m venv venv
source venv/bin/activate

# On Windows:
python -m venv venv
.\venv\Scripts\activate
```

### 3.Install dependencies
 ```bash
pip install fastapi uvicorn pydantic requests
``` 

### 4.Start the FastAPI server
```bash
uvicorn main:app --reload
```
