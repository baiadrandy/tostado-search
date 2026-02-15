# 🔍 Device Management Search Tool

A modern device inventory search system that searches **multiple sources at the same time** and shows you all available test devices in one place.

**Live Search** → JIRA + Airtable in parallel → **Instant Results** ⚡

---

## 📋 Table of Contents

- [What is This?](#what-is-this)
- [Quick Start (5 mins)](#quick-start-5-mins)
- [Features](#-features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Documentation](#documentation)
- [Common Tasks](#common-tasks)
- [Troubleshooting](#troubleshooting)

---

## What is This?

Imagine you manage test devices (iPhones, Androids, Laptops) stored across **multiple inventory systems** (JIRA, Airtable, etc.).

**Problem**: To find a device, you have to:

1. Log into JIRA
2. Search for the device
3. Log into Airtable
4. Search again
5. Combine results manually

**Solution**: This tool does all that for you! 🎉

```
One search box
        ↓
┌─────────────────────────┐
│ Query all systems at    │
│ the SAME TIME (parallel)│
└─────────────────────────┘
        ↓
   Instant results!
```

### Real Use Cases

✅ QA tester: "Give me all available iPhones" → See 7 devices across 2 systems  
✅ Developer: "Find a device with Pixel in the name" → Get Pixel 8, 7, 6 from all sources  
✅ Manager: "Show me which devices are assigned" → See utilization across locations

---

## ⚡ Quick Start (5 mins)

### Prerequisites

- **Python**: 3.11 or higher
- **Node.js**: 18 or higher
- **Git**: Any recent version

### Step 1: Clone & Navigate

```bash
# Clone the project
git clone https://github.com/yourusername/tostado-search.git
cd tostado-search
```

### Step 2: Backend Setup

```bash
cd backend

# Create virtual environment (isolated Python workspace)
python -m venv venv

# Activate it
venv\Scripts\activate  # Windows
# OR
source venv/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Create .env file (local configuration)
cp .env.example .env
```

### Step 3: Frontend Setup

```bash
cd ../frontend

# Install dependencies
npm install
```

### Step 4: Run Everything

**Terminal 1 - Backend**:

```bash
cd backend
venv\Scripts\activate  # Windows
python -m uvicorn app.main:app --reload --port 8000
```

**Terminal 2 - Frontend**:

```bash
cd frontend
npm run dev
```

### Step 5: Open in Browser

- **App**: http://localhost:5173
- **API Docs**: http://localhost:8000/docs (interactive!)

**That's it!** 🎉 You now have a working search tool.

---

## ✨ Features

### For Users

✅ **Search Multiple Sources** - Query JIRA and Airtable at the same time  
✅ **Instant Results** - Get aggregated results in ~150ms  
✅ **Device Details** - See which tester has each device  
✅ **Availability Status** - Know which devices are available vs assigned  
✅ **Location Info** - Find where each device is physically stored  
✅ **Performance Stats** - See response times from each source

### For Developers

✅ **Mock Data** - Develop without real APIs  
✅ **TypeScript** - Catch errors before runtime  
✅ **React + Redux** - Modern, maintainable UI  
✅ **FastAPI** - Clean, fast Python backend  
✅ **Well-Commented** - Code with teaching comments  
✅ **Fully Documented** - Multiple guides for different levels

---

## Technology Stack

### Backend (Python)

```
FastAPI (web framework)
└── Search Service (core logic)
    ├── JIRA Adapter (converts between formats)
    ├── Airtable Adapter
    └── Async/Await (parallel requests)
```

**Why?** FastAPI is fast, modern, and perfect for APIs.

### Frontend (JavaScript/React)

```
React (UI library)
├── Redux (manages data/state)
├── Material-UI (beautiful components)
├── TypeScript (catches errors)
└── Vite (fast bundler)
```

**Why?** React makes interactive UIs easy. Redux keeps state organized.

### How They Talk

```
Frontend (React)
    ↓
  API Request (REST + JSON)
    ↓
Backend (FastAPI)
    ↓ (parallel)
JIRA API ← → Airtable API
    ↓
   Combine Results
    ↓
  API Response (JSON)
    ↓
Frontend (Display)
```

---

## Project Structure

```
📁 tostado-search/
│
├─ 📁 backend/                    Python server
│  ├─ 📁 app/
│  │  ├─ main.py                 🎯 Starts the server
│  │  ├─ 📁 models/             Data structures (InventoryMatch, etc.)
│  │  ├─ 📁 services/           Business logic (how to search)
│  │  ├─ 📁 api/                API routes (/search, /health)
│  │  ├─ 📁 integrations/       Talk to JIRA, Airtable
│  │  └─ 📁 utils/              Helper functions, mock data
│  ├─ 📁 data/                  Mock device data (JSON files)
│  ├─ requirements.txt           Python packages to install
│  └─ .env.example               Configuration template
│
├─ 📁 frontend/                   React app
│  ├─ 📁 src/
│  │  ├─ App.tsx                 Main component
│  │  ├─ 📁 pages/              SearchPage.tsx (main search UI)
│  │  ├─ 📁 state/              Redux store & searchSlice
│  │  ├─ 📁 services/           API calls
│  │  ├─ 📁 styles/             CSS styling
│  │  └─ 📁 types/              TypeScript interfaces
│  ├─ package.json               JavaScript packages
│  └─ vite.config.ts             Build configuration
│
├─ 📁 docs/                       📚 Documentation
│  ├─ ARCHITECTURE.md            System design
│  └─ API_REFERENCE.md           API endpoints
│
├─ LEARNING_GUIDE.md             📖 Learn programming concepts
├─ SETUP_GUIDE.md                🛠️ Detailed setup instructions
└─ README.md                      📄 You are here!
```

**Pro Tip**: Start with the files marked 🎯 and 📖.

---

## Documentation

### 📖 For Beginners

| Document              | What's Inside                                   |
| --------------------- | ----------------------------------------------- |
| **LEARNING_GUIDE.md** | Learn programming concepts used in this project |
| **SETUP_GUIDE.md**    | Detailed setup + troubleshooting                |
| **README.md** (here)  | Project overview + quick start                  |

**Path**: New Developer? → SETUP_GUIDE.md → LEARNING_GUIDE.md → Code!

### 🔧 For Developers

| Document                  | What's Inside                             |
| ------------------------- | ----------------------------------------- |
| **docs/ARCHITECTURE.md**  | How the system is designed                |
| **docs/API_REFERENCE.md** | All API endpoints with examples           |
| **Code Comments**         | Inline explanations in .py and .tsx files |

**Path**: Want to modify code? → ARCHITECTURE.md → Check code comments

---

## Common Tasks

### ✅ Running Tests

**Backend**:

```bash
cd backend
pytest
```

**Frontend**:

```bash
cd frontend
npm run test
```

### 🔍 Test the API

Visit http://localhost:8000/docs and click on endpoints to test them interactively!

Or use curl:

```bash
curl -X POST http://localhost:8000/api/v1/search \
  -H "Content-Type: application/json" \
  -d '{"query": {"text": "iPhone", "field": "name"}}'
```

### 📝 Making a Code Change

1. **Both servers running** (so you see changes)
2. **Edit code** in your editor
3. **Save file**
4. **Changes appear instantly!** (hot reload)

### 🚀 Adding a Dependency

**Backend** (Python):

```bash
cd backend
pip install package_name
pip freeze > requirements.txt
```

**Frontend** (JavaScript):

```bash
cd frontend
npm install package_name
```

### 📊 Using Mock Data (No Real APIs)

In `backend/.env`:

```env
MOCK_MODE=true
```

Restart backend. Now it uses fake data instead of real JIRA/Airtable.

Perfect for **development without credentials**!

---

## Troubleshooting

### 🔴 Backend won't start: "Module not found"

```bash
# Solution: Activate virtual environment
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

Then start the server again.

### 🔴 Port 8000 already in use

```bash
# Option 1: Kill existing process (Mac/Linux)
lsof -ti:8000 | xargs kill -9

# Option 2: Use different port
python -m uvicorn app.main:app --port 8001
```

### 🔴 Frontend blank page

1. Open browser DevTools (F12)
2. Check console for red errors
3. Check terminal where you ran `npm run dev`
4. Most likely: backend not running or wrong API URL

### 🔴 npm install fails

```bash
# Clear cache and retry
npm cache clean --force
npm install
```

### 📚 Still stuck?

1. Check [SETUP_GUIDE.md](./SETUP_GUIDE.md) - Detailed troubleshooting
2. Check [LEARNING_GUIDE.md](./LEARNING_GUIDE.md) - Understand concepts
3. Google the error message - Likely someone had it
4. Open an issue on GitHub - We'll help!

---

## API Endpoints

### Health Check

```http
GET http://localhost:8000/api/v1/health
```

Response: `{"status": "ok"}`

### Search Devices

```http
POST http://localhost:8000/api/v1/search
Content-Type: application/json

{
  "query": {
    "text": "iPhone",
    "field": "name"
  },
  "sites": ["jira", "airtable"],
  "sort_by": "relevance",
  "limit": 50,
  "offset": 0
}
```

**Response** (example):

```json
{
  "search_id": "search_abc123",
  "results": [
    {
      "sku": "IPHONE-15-PRO-001",
      "name": "iPhone 15 Pro Max",
      "total_devices": 5,
      "available_count": 2,
      "assigned_count": 3,
      "matches": [
        {
          "device_id": "IPHONE-15-PRO-001-A",
          "location": "QA Lab 1",
          "assigned_to": "Jane Doe",
          "status": "assigned"
        },
        {
          "device_id": "IPHONE-15-PRO-001-B",
          "location": "QA Lab 1",
          "assigned_to": null,
          "status": "available"
        }
      ]
    }
  ],
  "execution_time_ms": 154,
  "sites_status": {
    "jira": { "status": "success", "response_time_ms": 92 },
    "airtable": { "status": "success", "response_time_ms": 155 }
  }
}
```

**See full API docs**: http://localhost:8000/docs

---

## Configuration

Create `backend/.env`:

```env
# Server Settings
DEBUG=false
HOST=0.0.0.0
PORT=8000

# Use mock data? (great for development!)
MOCK_MODE=true

# Real API Keys (only needed if not in MOCK_MODE)
JIRA_API_URL=https://your-jira.com
JIRA_API_KEY=your-key-here
AIRTABLE_API_KEY=your-key-here

# Logging
LOG_LEVEL=INFO
```

---

## Architecture Overview

```
┌──────────────────────────────────────────────────────────┐
│                    Frontend Browser                       │
│                   (React + Redux)                         │
│  ┌────────────────────────────────────────────────────┐  │
│  │ User types "iPhone" in search box                  │  │
│  │ Clicks Search button                               │  │
│  └────────────────────────────────────────────────────┘  │
└──────────────────┬───────────────────────────────────────┘
                   │ (HTTP POST /api/v1/search)
                   │ {"query": {"text": "iPhone"}}
                   ▼
┌──────────────────────────────────────────────────────────┐
│              Backend Server (FastAPI)                     │
│  ┌────────────────────────────────────────────────────┐  │
│  │ Receive search query                               │  │
│  └────────────────────────────────────────────────────┘  │
│                   │                                       │
│         ┌─────────┴──────────┐                          │
│         │                    │                          │
│         ▼                    ▼                          │
│   ┌──────────┐         ┌──────────┐                    │
│   │ JIRA     │         │ Airtable │                    │
│   │ Adapter  │         │ Adapter  │                    │
│   └────┬─────┘         └────┬─────┘                    │
│        │ (Parallel!)        │                          │
│        ▼                    ▼                          │
│   ┌──────────┐         ┌──────────┐                    │
│   │ Call     │         │ Call     │                    │
│   │ JIRA API │         │ Airtable │                    │
│   └────┬─────┘         │ API      │                    │
│        │               └────┬─────┘                    │
│        └─────────┬──────────┘                          │
│                  │ (Collect results)                   │
│                  ▼                                      │
│        ┌────────────────────┐                          │
│        │ Combine results    │                          │
│        │ Group by device    │                          │
│        │ Count available    │                          │
│        └────────┬───────────┘                          │
│                 │ (JSON response)                      │
└─────────────────┼──────────────────────────────────────┘
                  │
                  ▼
┌──────────────────────────────────────────────────────────┐
│                    Frontend Browser                       │
│                  Display results!                        │
│          ✅ 2 iPhones available in QA Lab 1             │
│          ✅ 3 iPhones in DevCenter (assigned)           │
└──────────────────────────────────────────────────────────┘
```

---

## Your First Contribution

Want to help? 🚀

**Easy tasks**:

1. Fix typos in documentation
2. Add comments to code
3. Improve error messages
4. Add new mock devices to test data

**Steps**:

1. Create a branch: `git checkout -b feature/my-idea`
2. Make changes
3. Test locally
4. Commit: `git commit -m "Add feature: description"`
5. Push: `git push origin feature/my-idea`
6. Open Pull Request on GitHub

**Tips**:

- Start with easy tasks
- Ask questions if stuck
- Read SETUP_GUIDE.md first

---

## Learning Resources

### 📚 Included in This Project

- [LEARNING_GUIDE.md](./LEARNING_GUIDE.md) - Programming concepts with video links
- [SETUP_GUIDE.md](./SETUP_GUIDE.md) - Detailed setup + debugging
- Code comments - Inline explanations

### 🌐 External Resources

- [Python Tutorial](https://www.python.org/about/gettingstarted/)
- [React Official Docs](https://react.dev)
- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/)

---

## Directory Quick Reference

```
Need to:                          Go to:
─────────────────────────────────────────────────────
Learn how to set up              → SETUP_GUIDE.md
Understand programming           → LEARNING_GUIDE.md
See API endpoints                → http://localhost:8000/docs
Modify search logic              → backend/app/services/search_service.py
Change UI                        → frontend/src/pages/SearchPage.tsx
Add test data                    → backend/data/mock_*.json
Check architecture               → docs/ARCHITECTURE.md
```

---

## Support & Help

### Getting Help

1. **Setup issues?** → [SETUP_GUIDE.md](./SETUP_GUIDE.md)
2. **Don't understand code?** → [LEARNING_GUIDE.md](./LEARNING_GUIDE.md)
3. **API questions?** → http://localhost:8000/docs (interactive!)
4. **General programming?** → Google, Stack Overflow
5. **Project-specific?** → Open GitHub issue

### Common Questions

**Q: Do I need real JIRA/Airtable credentials?**  
A: No! Set `MOCK_MODE=true` in `.env` to use fake data.

**Q: Can I change the UI colors?**  
A: Yes! Check `frontend/src/styles/`

**Q: How do I add a new inventory source?**  
A: See ARCHITECTURE.md for guide.

**Q: Is this production-ready?**  
A: With mock data, yes. For real APIs, test thoroughly first.

---

## What's Next?

1. ✅ Set up locally
2. ✅ Try a search
3. ✅ Read LEARNING_GUIDE.md
4. ✅ Read code with inline comments
5. ✅ Make a small change (fix typo, add comment)
6. ✅ Submit your first pull request!

---

## Project Status

| Component     | Status      | Notes                    |
| ------------- | ----------- | ------------------------ |
| Backend API   | ✅ Complete | Handles multiple sources |
| Frontend UI   | ✅ Complete | React + Material-UI      |
| Mock Data     | ✅ Complete | 52 test devices          |
| Documentation | ✅ Complete | Beginner-friendly guides |
| Real APIs     | 🟡 Optional | Configure .env if needed |

---

## License

[Your License Here]

---

## Questions?

📧 Email: your-email@company.com  
💬 Slack: #device-search channel  
🐙 GitHub: Open an issue

---

## Happy Coding! 🚀

You're now part of the team! Welcome aboard! 🎉

**Remember**: Every expert was once a beginner. Ask questions, experiment, and have fun!
