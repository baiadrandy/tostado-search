# ⚡ Quick Reference - For When You Need It Fast

## Start Here Quick Guide

```bash
# 1. Clone & navigate
git clone <repo-url>
cd tostado-search

# 2. Backend setup (one time)
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
cp .env.example .env

# 3. Frontend setup (one time)
cd ../frontend
npm install

# 4. Terminal 1 - Start backend
cd backend
venv\Scripts\activate
python -m uvicorn app.main:app --reload --port 8000

# 5. Terminal 2 - Start frontend
cd frontend
npm run dev

# 6. Open browser
# Frontend: http://localhost:5173
# API Docs: http://localhost:8000/docs
```

---

## Quick Navigation

### Learning

- **New to programming?** → Read `LEARNING_GUIDE.md`
- **Need setup help?** → Read `SETUP_GUIDE.md`
- **Want overview?** → Read `README_NEW.md`
- **Understanding code?** → Check code comments + `HANDOFF_SUMMARY.md`

### Working on Code

- **Backend search logic** → `backend/app/services/search_service.py`
- **Frontend UI** → `frontend/src/pages/SearchPage.tsx`
- **Data models** → `backend/app/models/search.py`
- **Redux state** → `frontend/src/state/slices/searchSlice.ts`
- **Mock data** → `backend/data/mock_*.json`

### Testing

- **Interactive API** → http://localhost:8000/docs
- **Run backend tests** → `cd backend && pytest`
- **Run frontend tests** → `cd frontend && npm run test`

### Debugging

- **Browser console** → Press F12
- **Backend logs** → Check terminal where server runs
- **API response** → Use http://localhost:8000/docs to test

---

## Common Commands

### Backend

```bash
# Activate virtual env (every time!)
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux

# Run server (with hot reload)
python -m uvicorn app.main:app --reload --port 8000

# Run tests
pytest

# Add dependency
pip install package_name
pip freeze > requirements.txt

# Stop server
Ctrl+C
```

### Frontend

```bash
# Run development server
npm run dev

# Run tests
npm run test

# Build for production
npm run build

# Add dependency
npm install package_name

# Stop server
Ctrl+C
```

### Git

```bash
# Create new branch
git checkout -b feature/my-feature

# Check status
git status

# Add all changes
git add .

# Commit
git commit -m "Description of change"

# Push to GitHub
git push origin feature/my-feature

# Create pull request
# (Go to GitHub website)
```

---

## File Purposes at a Glance

| File/Folder                                | Purpose            | Edit When...             |
| ------------------------------------------ | ------------------ | ------------------------ |
| `README_NEW.md`                            | Project overview   | Changing features        |
| `LEARNING_GUIDE.md`                        | Learning resources | Adding concepts          |
| `SETUP_GUIDE.md`                           | Setup instructions | Setup changes            |
| `backend/app/models/search.py`             | Data structures    | Adding fields            |
| `backend/app/services/search_service.py`   | Search logic       | Changing search behavior |
| `frontend/src/pages/SearchPage.tsx`        | UI component       | Changing UI              |
| `frontend/src/state/slices/searchSlice.ts` | State management   | Changing state           |
| `backend/data/mock_*.json`                 | Test data          | Adding test devices      |

---

## Error Quick Fix

| Error                 | Solution                                               |
| --------------------- | ------------------------------------------------------ |
| "Module not found"    | Activate venv: `venv\Scripts\activate`                 |
| "Port 8000 in use"    | `lsof -ti:8000 \| xargs kill -9` (Mac/Linux)           |
| "npm ERR"             | `npm cache clean --force && npm install`               |
| "Blank page"          | Press F12, check browser console for errors            |
| "Backend won't start" | Check that you're in backend folder and venv activated |

---

## Key Concepts

### Federated Search

Search multiple systems at the same time (not one after another)

- 2 sources in parallel = ~2x faster
- 5 sources in parallel = ~5x faster

### Async/Await

Run multiple tasks at the same time

```python
# Old: Wait for JIRA (100ms), then wait for Airtable (150ms) = 250ms
# New: Start both, wait for slower one = 150ms
```

### Redux

Centralized data storage for the app

```
Component → Dispatch Action → Reducer Updates Store → Component Re-renders
```

### Adapters

Convert between different formats

```
Our format ↔ Adapter ↔ JIRA format
Our format ↔ Adapter ↔ Airtable format
```

---

## Testing Your Changes

### Quick Test Cycle

1. Make code change
2. Save file
3. Browser auto-refreshes (frontend) or server restarts (backend)
4. Try it in the app
5. Check browser console (F12) for errors
6. Check backend terminal for errors

### Full Test

```bash
# 1. Stop everything
Ctrl+C (in each terminal)

# 2. Run tests
cd backend && pytest
cd frontend && npm run test

# 3. Start servers fresh
# Terminal 1
cd backend && python -m uvicorn app.main:app --reload --port 8000

# Terminal 2
cd frontend && npm run dev

# 4. Test manually in browser
```

---

## Making Your First Contribution

### Beginner Contribution Ideas

1. **Fix a typo** in documentation
2. **Add a comment** to code
3. **Change a color** in UI
4. **Add a mock device** to test data
5. **Update error message** to be clearer

### Steps

```bash
# 1. Create branch
git checkout -b feature/my-change

# 2. Make change
# Edit files...

# 3. Test it works
# Run app, try feature

# 4. Commit
git add .
git commit -m "Change: description"

# 5. Push
git push origin feature/my-change

# 6. Create PR
# Go to GitHub, click "Create Pull Request"
```

---

## Documentation Map

```
Want to...                          Read...
────────────────────────────────────────────────────────
Get running fast                    README_NEW.md
Learn concepts                      LEARNING_GUIDE.md
Detailed setup                      SETUP_GUIDE.md
Understand architecture             docs/ARCHITECTURE.md
Learn API endpoints                 http://localhost:8000/docs
Understand code                     Code comments + HANDOFF_SUMMARY.md
Make first contribution             SETUP_GUIDE.md (Contributing section)
```

---

## Access Points

```
What                Where
────────────────────────────────────────────────────────
Frontend App        http://localhost:5173
Backend API         http://localhost:8000
API Documentation   http://localhost:8000/docs
API Testing         http://localhost:8000/docs (interactive!)
Swagger Docs        http://localhost:8000/docs
Health Check        http://localhost:8000/api/v1/health
```

---

## Dev Server Hot Reload

### Backend (Python)

```bash
python -m uvicorn app.main:app --reload --port 8000
                                ↑ auto-restart on code changes
```

✅ Automatically restarts when you save code  
✅ Preserves state in Redux/memory  
✅ Sometimes need browser F5 to refresh

### Frontend (React)

```bash
npm run dev
```

✅ Automatically refreshes browser when you save  
✅ Hot reload (preserves component state)  
✅ Shows errors in browser console instantly

---

## Environment Setup

### `.env` File Location

`backend/.env` (create from `.env.example`)

```env
# Testing/Development (no real APIs needed)
MOCK_MODE=true

# When ready to use real APIs
MOCK_MODE=false
JIRA_API_KEY=your-key
AIRTABLE_API_KEY=your-key
```

**❌ Never commit `.env` file!**  
**✅ Always use `.env.example` template**

---

## Branch Naming Conventions

```
feature/add-new-feature      ← New feature
fix/fix-search-bug           ← Bug fix
docs/update-readme           ← Documentation
refactor/clean-up-code       ← Code cleanup
test/add-tests               ← Adding tests
```

---

## Commit Message Format

```
Add: Description (for new features)
Fix: Description (for bugs)
Update: Description (for changes)
Docs: Description (for documentation)
Test: Description (for tests)
Refactor: Description (for cleanup)

Example:
git commit -m "Add: Search by location filter"
git commit -m "Fix: Backend timeout error"
git commit -m "Update: Improve error messages"
```

---

## Files You Should NEVER Touch

- ❌ `node_modules/` (auto-generated)
- ❌ `venv/` (auto-generated)
- ❌ `.env` (your local config - don't commit!)
- ❌ `dist/` (auto-generated)
- ❌ `__pycache__/` (auto-generated)

---

## Keyboard Shortcuts

### VS Code

```
Ctrl+Shift+D      Debug mode
Ctrl+`            Open terminal
Ctrl+/            Comment/uncomment
F12               Browser dev tools
```

### Browser

```
F12               Developer tools
Ctrl+R / Cmd+R    Hard refresh
Ctrl+Shift+K      Delete line
```

---

## Need Help? Check This

```
Error                          Check...
────────────────────────────────────────────────────────
"Module not found"             SETUP_GUIDE.md → Virtual env section
Port already in use            SETUP_GUIDE.md → Troubleshooting
npm install fails              SETUP_GUIDE.md → npm troubleshooting
Don't understand code          Code comments + LEARNING_GUIDE.md
Don't understand concept       LEARNING_GUIDE.md (find concept)
API not working                http://localhost:8000/docs (test there)
UI not showing                 Browser F12 console for errors
Weird behavior                 Clear cache, restart servers
```

---

## Remember

✅ Activate virtual environment **every time** you work on backend  
✅ **Read the comments** in code - they explain things!  
✅ **Test in browser** before committing  
✅ **Check browser console** (F12) for frontend errors  
✅ **Check terminal** for backend errors  
✅ **Ask questions** when stuck - everyone does!

---

## You've Got This! 🚀

Stuck? Just:

1. Check the relevant guide
2. Read the code comments
3. Google the error
4. Ask for help

Happy coding! 💪
