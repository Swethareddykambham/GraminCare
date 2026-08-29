# 🏥 GraminCare – Accessible AI Healthcare Assistant

GraminCare is a multilingual, voice‑first healthcare‑assistance prototype built for rural communities. It provides **explainable risk assessment** (LOW/MODERATE/HIGH), **medicine reminders**, **appointment booking**, **health records**, and a **professional admin dashboard** – all with a premium, responsive UI.

**Live Demo URL:** _[Insert your Streamlit Cloud link here]_

---

## 🚀 Quick Start (Local Development)

### 1. Clone or Download the Project
```bash
git clone https://github.com/Swethareddykambham/GraminCare.git
cd GraminCare
```

### 2. Create a Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate      # On Linux/Mac
# venv\Scripts\activate       # On Windows
```

### 3. Install Core Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. (Optional) Enable Voice Input
Voice uses OpenAI Whisper. Install the extra dependencies if you want speech‑to‑text:
```bash
pip install openai-whisper torch torchaudio numpy
```
*If you skip this, the app will still work perfectly via text input – it will just show a friendly message when you click the voice button.*

### 5. Run the Application
```bash
streamlit run app.py
```

Your default browser will open at **http://localhost:8501**. You can now explore all features.

---

## 📁 Project Structure
```
GraminCare/
├── app.py                  # Main router & premium landing page
├── database.py             # Session‑state storage (CRUD)
├── language.py             # Multilingual dictionary (EN/TE/HI)
├── ai.py                   # Rule‑based symptom extraction & risk engine
├── voice.py                # Optional Whisper integration (lazy‑loaded)
├── chat_view.py            # Consultation interface
├── appointment_view.py     # Appointment booking & listing
├── medicine_view.py        # Medicine reminders tracker
├── health_record_view.py   # Past consultations history
├── emergency_view.py       # Emergency guidance (112)
├── admin_view.py           # Professional dashboard & escalation management
├── hospitals.py            # Loader for hospital JSON data
├── hospitals.json          # Mock facility data (replace with real data)
├── requirements.txt        # Core Python dependencies
├── .gitignore              # Excludes venv, cache, secrets
└── README.md               # This file
```

---

## 🛠️ Deploy to Streamlit Cloud (Free Hosting)

### 1. Push Your Code to GitHub
If you haven't already, initialise Git and push to your repository:
```bash
git init
git add .
git commit -m "Initial commit – GraminCare prototype"
git remote add origin https://github.com/Swethareddykambham/GraminCare.git
git branch -M main
git push -u origin main
```
> **If you get an HTTP/2 error**, run:  
> `git config --global http.version HTTP/1.1`  
> and then retry the push.

### 2. Deploy on Streamlit Cloud
- Go to [share.streamlit.io](https://share.streamlit.io)
- Sign in with your GitHub account.
- Click **"New app"**.
- Select your repository (`Swethareddykambham/GraminCare`), branch `main`, and main file `app.py`.
- Click **"Deploy"**.

In ~2 minutes you’ll get a public URL like:  
`https://gramincare-swethareddykambham.streamlit.app`

---

## ✅ Testing the App (Jury Demo)

| Test | Action | Expected Result |
| :--- | :--- | :--- |
| Language Switch | Sidebar → Select Telugu | All UI text changes to Telugu |
| High‑Risk Alert | Type *"chest pain and difficulty breathing"* in Consult | 🔴 HIGH risk + escalation appears in Admin |
| Emergency Page | Click Emergency | Displays **112** with a click‑to‑call link |
| Appointment | Fill form → submit | Shows in "My Appointments" list |
| Admin Dashboard | Click Admin | Shows statistics and escalated cases |

---

## 🔧 Environment Variables (Optional)
The prototype works without any secrets. If you later integrate Supabase or Twilio, create a `.streamlit/secrets.toml` file:
```toml
# .streamlit/secrets.toml
[connections.supabase]
SUPABASE_URL = "your-url"
SUPABASE_KEY = "your-key"
```
**Never commit this file** – it's already in `.gitignore`.

---

## 📄 License
This project is for educational and hackathon demonstration purposes only. Not for clinical use.

---

## 🤝 Contributing
For issues or suggestions, please open a GitHub issue or contact the team.

---

**Made with ❤️ for rural communities.**
