# 🚀 Setup & Contribution Guide

Welcome! This guide will help you set up the project locally and start contributing.

## Table of Contents

- [Project Overview](#project-overview)
- [System Requirements](#system-requirements)
- [Quick Start (5 minutes)](#quick-start-5-minutes)
- [Detailed Setup](#detailed-setup)
- [Project Structure](#project-structure)
- [Common Tasks](#common-tasks)
- [Debugging Tips](#debugging-tips)
- [Making Your First Contribution](#making-your-first-contribution)
- [Code Style Guidelines](#code-style-guidelines)

---

## Project Overview

**What is this?**
A federated device inventory search tool that queries multiple sources (JIRA, Airtable) simultaneously and shows you all available test devices in one place.

**Technology Stack:**

- **Backend**: Python + FastAPI (modern, fast web framework)
- **Frontend**: React + TypeScript + Material-UI (beautiful, interactive UI)
- **State Management**: Redux Toolkit (manages app-wide data)
- **Database**: Mock data (JSON files for now)

**Key Features:**

- Search across multiple inventory systems at once
- See which devices are available vs assigned
- Know which tester has each device
- Real-time performance metrics

---

## System Requirements

### Minimum Requirements

- **Python**: 3.11 or higher
- **Node.js**: 18 or higher
- **Git**: 2.30 or higher
- **VS Code**: Latest version (recommended)

### Optional (For Docker)

- **Docker Desktop**: Latest version
- **Docker Compose**: 2.0 or higher

### Check Your Versions

```bash
# Check Python version
python --version

# Check Node.js version
node --version

# Check npm version
npm --version

# Check git version
git --version
```

If any are missing or too old, install/update them first!

---

## Quick Start (5 minutes)

The fastest way to get everything running:

### Step 1: Clone the Repository

```bash
cd d:\develop
git clone https://github.com/yourusername/tostado-search.git
cd tostado-search
```

### Step 2: Setup Backend

```bash
cd backend
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy example environment file
cp .env.example .env
```

### Step 3: Setup Frontend

```bash
cd ../frontend
npm install
```

### Step 4: Start Everything

**Option A: Using VS Code (Recommended)**

1. Open the project in VS Code
2. Press `Ctrl+Shift+D` (or click the Debug icon on the left)
3. Select "Full Stack (Backend + Frontend)"
4. Click the play button

**Option B: Using Terminal**

Terminal 1 (Backend):

```bash
cd backend
venv\Scripts\activate  # Windows
python -m uvicorn app.main:app --reload --port 8000
```

Terminal 2 (Frontend):

```bash
cd frontend
npm run dev
```

### Step 5: Access the App

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **API Testing**: http://localhost:8000/redoc

**Success!** 🎉 You should see the search interface in your browser.

---

## Detailed Setup

### Backend Setup Explained

#### What is a Virtual Environment?

A **virtual environment** is an isolated Python workspace. Think of it like having multiple separate installations of Python on your computer.

**Why use it?**

- Keep project dependencies separate
- Different projects can use different package versions
- Don't pollute your system Python

#### Step-by-Step Backend Setup

```bash
# 1. Navigate to backend folder
cd backend

# 2. Create virtual environment (one-time)
python -m venv venv
# This creates a folder named "venv" with Python isolated inside

# 3. Activate virtual environment (do this every time you work on the project)
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
# You should see "(venv)" at the start of your terminal line

# 4. Verify activation
python -c "import sys; print(sys.prefix)"
# Should show path to venv folder

# 5. Copy environment file
cp .env.example .env
# This creates your local .env file (NEVER commit this!)

# 6. Install dependencies
pip install -r requirements.txt
# This downloads and installs all required packages

# 7. Run the server
python -m uvicorn app.main:app --reload --port 8000
# --reload: Automatically restart when you change code
# --port 8000: Run on port 8000
```

#### Testing Backend is Running

```bash
# In a new terminal (keep backend running in first terminal):
curl http://localhost:8000/health

# Should return: {"status": "ok"}
```

### Frontend Setup Explained

#### What is Node Modules?

`node_modules` is a folder containing all JavaScript dependencies (libraries).

**Why so big?** Many libraries depend on other libraries (tree of dependencies).

#### Step-by-Step Frontend Setup

```bash
# 1. Navigate to frontend folder
cd frontend

# 2. Install dependencies (one-time, creates node_modules folder)
npm install
# This reads package.json and downloads all required packages

# 3. Run development server
npm run dev
# Starts the React dev server with hot reload
# Changes to code automatically reload in browser

# 4. Build for production (when deploying)
npm run build
# Creates optimized, minified version in dist/ folder
```

#### Testing Frontend is Running

Open http://localhost:5173 in your browser.
You should see the search interface!

---

## Project Structure

Here's what each folder does:

```
tostado-search/
├── backend/                    # Python FastAPI server
│   ├── app/
│   │   ├── main.py            # Application entry point
│   │   ├── models/            # Data models (what data looks like)
│   │   ├── services/          # Business logic (search service)
│   │   ├── api/               # API routes/endpoints
│   │   ├── adapters/          # Convert between our format and external systems
│   │   ├── integrations/      # Connect to external services (JIRA, Airtable)
│   │   ├── core/              # Configuration, logging, auth
│   │   └── utils/             # Helper functions
│   ├── data/                  # Mock data (JSON files)
│   ├── tests/                 # Unit tests
│   ├── requirements.txt       # Python dependencies
│   └── .env.example           # Environment variables template
│
├── frontend/                   # React TypeScript app
│   ├── src/
│   │   ├── pages/             # Page components (SearchPage)
│   │   ├── components/        # Reusable UI components
│   │   ├── state/             # Redux state management
│   │   ├── services/          # API calls (searchAPI)
│   │   ├── styles/            # CSS and styling
│   │   ├── types/             # TypeScript type definitions
│   │   ├── App.tsx            # Main app component
│   │   └── main.tsx           # React entry point
│   ├── public/                # Static assets (images, icons)
│   ├── package.json           # JavaScript dependencies
│   └── tsconfig.json          # TypeScript configuration
│
├── docs/                      # Documentation files
├── LEARNING_GUIDE.md          # Learning resources
├── README.md                  # Main documentation
└── docker-compose.yml         # Docker setup (if using Docker)
```

### Understanding the Folder Structure

**Backend (`app/`)**:

- `main.py`: Starts the server (like a "main" in C/Java)
- `models/`: Defines data structures (what a Device looks like)
- `services/`: Contains business logic (how to search)
- `api/`: API routes (what endpoints exist)
- `adapters/`: Convert between formats (our format ↔️ JIRA/Airtable)

**Frontend (`src/`)**:

- `pages/`: Full-page components (SearchPage)
- `state/`: Redux store and slices (global data)
- `services/`: Call backend API
- `styles/`: CSS styling
- `types/`: TypeScript types (what data types exist)

---

## Common Tasks

### Running Tests

```bash
# Backend tests
cd backend
pytest tests/

# Frontend tests
cd frontend
npm run test
```

### Making a Code Change

1. **Start the dev servers** (so you see changes live):

   ```bash
   # Terminal 1: Backend
   cd backend
   venv\Scripts\activate
   python -m uvicorn app.main:app --reload --port 8000

   # Terminal 2: Frontend
   cd frontend
   npm run dev
   ```

2. **Make your change** in your editor

3. **Backend changes**: Server auto-restarts (thanks to `--reload`)

4. **Frontend changes**: Browser auto-refreshes

### Adding a New Dependency

**Backend** (Python):

```bash
cd backend
pip install package_name
pip freeze > requirements.txt  # Update requirements file
```

**Frontend** (JavaScript):

```bash
cd frontend
npm install package_name
```

### Running Backend in Mock Mode

Mock mode uses fake data instead of real JIRA/Airtable APIs.

In `backend/.env`:

```
MOCK_MODE=true
```

Then restart the backend server.

### Testing the API

**Option 1: Using Swagger UI** (most user-friendly)

1. Visit http://localhost:8000/docs
2. Click on the endpoint
3. Click "Try it out"
4. Enter parameters
5. Click "Execute"

**Option 2: Using curl** (command line)

```bash
curl -X POST http://localhost:8000/api/v1/search \
  -H "Content-Type: application/json" \
  -d '{"query": {"text": "iPhone", "field": "name"}}'
```

**Option 3: Using Postman** (dedicated tool)

1. Download [Postman](https://www.postman.com/downloads/)
2. Create new request
3. Method: POST
4. URL: http://localhost:8000/api/v1/search
5. Body (raw JSON):
   ```json
   { "query": { "text": "iPhone", "field": "name" } }
   ```

---

## Debugging Tips

### Backend Issues

**Problem**: "Module not found"

```bash
# Solution: Activate virtual environment
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

**Problem**: "Port 8000 already in use"

```bash
# Solution: Kill the existing process or use different port
# Windows:
netstat -ano | findstr :8000
taskkill /PID <pid> /F

# Mac/Linux:
lsof -ti:8000 | xargs kill -9

# Or use different port:
python -m uvicorn app.main:app --reload --port 8001
```

**Problem**: "Connection to JIRA failed"

```
# Check .env file has correct credentials
# Or set MOCK_MODE=true to use fake data
```

### Frontend Issues

**Problem**: "npm install fails"

```bash
# Solution: Clear cache and try again
npm cache clean --force
npm install
```

**Problem**: "Port 5173 already in use"

```bash
# Vite usually picks a different port automatically
# Or specify port:
npm run dev -- --port 3000
```

**Problem**: "Blank page loads"

```
Check browser console (F12) for error messages
```

### General Debugging

**Check logs:**

- Backend logs appear in terminal where server runs
- Frontend logs appear in browser console (F12)
- Look for red error messages or yellow warnings

**Use debug mode:**

- Backend: Set `DEBUG=true` in `.env`
- Frontend: Use Redux DevTools browser extension

---

## Making Your First Contribution

### Workflow

1. **Create a branch** for your feature/fix:

   ```bash
   git checkout -b feature/my-feature
   ```

2. **Make your changes**:
   - Modify code files
   - Test locally
   - Run tests

3. **Add and commit** changes:

   ```bash
   git add .
   git commit -m "Add feature: my feature description"
   ```

4. **Push to GitHub**:

   ```bash
   git push origin feature/my-feature
   ```

5. **Create a Pull Request** on GitHub

### Good First Contributions

**Easy tasks to start with:**

- Fix typos in code or documentation
- Improve comments (especially non-obvious code)
- Add console logging for debugging
- Fix styling issues (colors, spacing)
- Update documentation

**Avoid complex tasks** until you understand the codebase better:

- Changing the search algorithm
- Adding new data sources
- Restructuring folders

### Testing Your Changes

**Before creating a pull request, test:**

```bash
# Backend
cd backend
pytest tests/

# Frontend
cd frontend
npm run test

# Manual testing
# 1. Start both servers
# 2. Try the app in browser
# 3. Perform several searches
# 4. Check browser console for errors (F12)
# 5. Check backend terminal for errors
```

---

## Code Style Guidelines

### Python (Backend)

**Follow PEP 8:**

```python
# ✅ Good
def search_devices(query: str, field: str) -> List[Device]:
    """Search for devices matching query."""
    results = []
    for device in devices:
        if field == "name" and query in device.name:
            results.append(device)
    return results

# ❌ Bad
def searchDevices(q,f): # Wrong naming, no docs
    r=[]
    for d in devices:
        if f=='name' and q in d.name:
            r.append(d)
    return r
```

**Guidelines:**

- Use `snake_case` for functions and variables
- Use `CamelCase` for classes
- Add docstrings to functions
- Keep lines under 100 characters
- Add comments for complex logic

### TypeScript/React (Frontend)

**Follow TypeScript best practices:**

```typescript
// ✅ Good
interface SearchResult {
  deviceId: string;
  name: string;
  status: "available" | "assigned";
}

const DeviceCard: React.FC<{ device: SearchResult }> = ({ device }) => {
  return (
    <div>
      <h3>{device.name}</h3>
      <p>Status: {device.status}</p>
    </div>
  );
};

// ❌ Bad
const DeviceCard = ({ device }: any) => {  // Bad: 'any' type
  return <div>{device.name}</div>;  // No type safety
};
```

**Guidelines:**

- Use `camelCase` for variables and functions
- Use `PascalCase` for component names
- Avoid `any` type - be specific with types
- Add JSDoc comments to complex components
- Use Material-UI components instead of raw HTML

### Comments

**Write helpful comments:**

```typescript
// ❌ Bad: Obvious comment
const x = 5; // Set x to 5

// ✅ Good: Explains why
const MAX_RETRY_ATTEMPTS = 5; // Allow 5 retries for network failures

// ❌ Bad: No comment on complex logic
return results.filter((r) => r.a > 0 && r.b < 10);

// ✅ Good: Explains complex logic
// Filter to only show devices with availability and reasonable location
return results.filter((r) => r.available_count > 0 && r.assigned_count < 10);
```

---

## Getting Help

### Resources

- **Questions?** Check [LEARNING_GUIDE.md](./LEARNING_GUIDE.md)
- **API Docs?** Go to http://localhost:8000/docs
- **Error Messages?** Search them on Stack Overflow
- **Project Issues?** Open an issue on GitHub

### Where to Ask

1. **Google/Stack Overflow**: Most programming questions
2. **GitHub Issues**: Project-specific bugs
3. **Discord/Slack**: Team communication (if available)
4. **README files**: Project documentation

### Before Asking a Question

1. ✅ Read the documentation
2. ✅ Search if someone asked it before
3. ✅ Try to reproduce the issue
4. ✅ Check error messages carefully
5. ✅ Ask the question with:
   - What you tried
   - What error you got
   - What you expected
   - System info (OS, Python version, etc.)

---

## Next Steps

1. ✅ Clone the repository
2. ✅ Follow "Quick Start" section
3. ✅ Make a small change and verify it works
4. ✅ Read LEARNING_GUIDE.md to understand concepts
5. ✅ Pick an easy issue and submit a pull request!

---

## Troubleshooting

### Still stuck?

1. **Check the logs** - Look for error messages
2. **Google the error** - Very likely someone had it before
3. **Restart everything** - Stop servers, close terminals, start fresh
4. **Delete node_modules** (frontend only):
   ```bash
   cd frontend
   rm -r node_modules package-lock.json  # Mac/Linux
   rmdir /s node_modules & del package-lock.json  # Windows
   npm install
   ```
5. **Create an issue** on GitHub with:
   - Error message
   - What you're trying to do
   - Your system info

---

## Happy Coding! 🚀

Welcome to the team! Don't hesitate to ask questions - everyone started as a beginner.

Have fun building! 💪
