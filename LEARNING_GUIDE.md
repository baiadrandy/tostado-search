# 🎓 Learning Guide: Device Management Search Tool

Welcome to the **Device Management Search Tool** project! This guide is designed to help you understand the concepts and technologies used in this codebase. Don't worry if you're new to programming—we'll break everything down into digestible pieces!

---

## Table of Contents

1. [Understanding the Project](#understanding-the-project)
2. [Foundational Programming Concepts](#foundational-programming-concepts)
3. [Web Development Fundamentals](#web-development-fundamentals)
4. [Frontend (React) Concepts](#frontend-react-concepts)
5. [Backend (Python/FastAPI) Concepts](#backend-pythonfastapi-concepts)
6. [Advanced Topics](#advanced-topics)
7. [Learning Path Recommendation](#learning-path-recommendation)

---

## Understanding the Project

### What Does This Project Do?

This tool is a **device inventory search system**. Imagine you have test devices (iPhones, Androids, Laptops) stored in multiple locations with multiple systems tracking them. This tool lets you search for devices across ALL systems at once and see which ones are available.

**Real-world analogy**: It's like having a library with multiple warehouses, and you can search all warehouses simultaneously to find a book and see if it's checked out.

### Key Concepts to Know

#### 1. **Federated Search**

- **What it is**: Searching multiple sources at the same time
- **Why it matters**: Instead of checking each system one by one, we get results from all systems in parallel
- **Video**: [What is Federated Search?](https://www.youtube.com/watch?v=JZxlCLhBQZc)
- **Article**: [Federated Search Explained](https://www.algolia.com/blog/ux/what-is-federated-search/)

#### 2. **API (Application Programming Interface)**

- **What it is**: A way for programs to talk to each other
- **Real analogy**: Like a waiter at a restaurant—you request food, the waiter brings it to the kitchen, then brings it back to you
- **Video**: [APIs Explained Simply](https://www.youtube.com/watch?v=s7wmiS2mSXY)
- **Interactive Demo**: [REST API Basics](https://www.postman.com/api-101/)

#### 3. **REST (Representational State Transfer)**

- **What it is**: A standard way to design APIs using HTTP methods
- **HTTP Methods**:
  - `GET` = Retrieve data
  - `POST` = Send/create data
  - `PUT` = Update data
  - `DELETE` = Remove data
- **Video**: [REST API Fundamentals](https://www.youtube.com/watch?v=iYM2zFP3Zn0)
- **Documentation**: [REST API Design Best Practices](https://restfulapi.net/)

#### 4. **JSON (JavaScript Object Notation)**

- **What it is**: A simple format for storing and exchanging data
- **Example**:
  ```json
  {
    "device_id": "PIXEL-8-PRO-002-A",
    "name": "Google Pixel 8 Pro",
    "assigned_to": "Jane Doe",
    "status": "assigned"
  }
  ```
- **Video**: [JSON Explained](https://www.youtube.com/watch?v=iiADhChRriM)
- **Guide**: [JSON.org Documentation](https://www.json.org/)

---

## Foundational Programming Concepts

### 1. **Variables and Data Types**

**What it is**: Storage containers for information with specific types.

```python
# Python examples
name = "Jane Doe"           # String (text)
device_count = 5            # Integer (whole number)
available_ratio = 0.8       # Float (decimal number)
is_available = True         # Boolean (True or False)
```

**Resources**:

- 📺 Video: [Python Variables & Data Types](https://www.youtube.com/watch?v=ohCDDZLT1mI)
- 📖 Tutorial: [W3Schools Python Variables](https://www.w3schools.com/python/python_variables.asp)

### 2. **Lists (Arrays)**

**What it is**: An ordered collection of items.

```python
# List of devices
devices = [
    "iPhone 15 Pro",
    "Google Pixel 8",
    "MacBook Pro"
]

# Access items (zero-indexed, so first item is 0)
first_device = devices[0]  # "iPhone 15 Pro"
```

**Resources**:

- 📺 Video: [Python Lists Explained](https://www.youtube.com/watch?v=EGQcSx92bNs)
- 📖 Tutorial: [W3Schools Python Lists](https://www.w3schools.com/python/python_lists.asp)

### 3. **Dictionaries (Objects)**

**What it is**: A collection of key-value pairs (like a real dictionary mapping words to definitions).

```python
# Device information
device = {
    "device_id": "PIXEL-8-PRO-002-A",
    "name": "Google Pixel 8 Pro",
    "assigned_to": "Jane Doe",
    "status": "assigned"
}

# Access values using keys
device_name = device["name"]  # "Google Pixel 8 Pro"
```

**Resources**:

- 📺 Video: [Python Dictionaries](https://www.youtube.com/watch?v=XCcRNfly-7g)
- 📖 Tutorial: [W3Schools Python Dictionaries](https://www.w3schools.com/python/python_dictionaries.asp)

### 4. **Functions**

**What it is**: Reusable blocks of code that perform a specific task.

```python
# Define a function
def search_devices(query):
    """Search for devices by query"""
    # Function body
    return results

# Call the function
results = search_devices("iPhone")
```

**Resources**:

- 📺 Video: [Python Functions](https://www.youtube.com/watch?v=u-OmVr_fF_c)
- 📖 Tutorial: [W3Schools Python Functions](https://www.w3schools.com/python/python_functions.asp)

### 5. **Classes and Objects**

**What it is**: A blueprint for creating objects with properties and methods.

```python
# Define a class
class Device:
    def __init__(self, device_id, name):
        self.device_id = device_id
        self.name = name

    def get_info(self):
        return f"{self.device_id}: {self.name}"

# Create an object (instance)
phone = Device("PIXEL-001", "Google Pixel 8")
print(phone.get_info())  # "PIXEL-001: Google Pixel 8"
```

**Resources**:

- 📺 Video: [Python Classes & Objects](https://www.youtube.com/watch?v=wfcWRAxRVBA)
- 📖 Tutorial: [W3Schools Python Classes](https://www.w3schools.com/python/python_classes.asp)

### 6. **Loops**

**What it is**: Repeating code multiple times.

```python
# Loop through a list
devices = ["iPhone", "Pixel", "Galaxy"]
for device in devices:
    print(device)

# Loop a specific number of times
for i in range(3):
    print(f"Device {i}")
```

**Resources**:

- 📺 Video: [Python Loops](https://www.youtube.com/watch?v=94UHCEmprCY)
- 📖 Tutorial: [W3Schools Python Loops](https://www.w3schools.com/python/python_for_loops.asp)

### 7. **Conditional Statements**

**What it is**: Code that runs based on conditions (if/else).

```python
status = "available"

if status == "available":
    print("Device is available!")
elif status == "assigned":
    print("Device is assigned")
else:
    print("Unknown status")
```

**Resources**:

- 📺 Video: [Python If/Else](https://www.youtube.com/watch?v=1gsB3At-Bp8)
- 📖 Tutorial: [W3Schools Python If/Else](https://www.w3schools.com/python/python_conditions.asp)

---

## Web Development Fundamentals

### 1. **Client-Server Model**

**What it is**: Two programs communicating over the internet.

```
┌─────────────────┐                    ┌──────────────────┐
│ Client (Browser)│ ──request data───> │ Server (Backend) │
│                 │ <──send response── │                  │
└─────────────────┘                    └──────────────────┘
```

- **Client**: Your browser (frontend)
- **Server**: The computer running the application (backend)

**Resources**:

- 📺 Video: [Client-Server Model Explained](https://www.youtube.com/watch?v=hGYKOrP2KWM)
- 📖 Article: [MDN: Client-Server](https://developer.mozilla.org/en-US/docs/Learn/Server-side/First_steps/Client-Server_overview)

### 2. **HTTP (HyperText Transfer Protocol)**

**What it is**: The language web browsers and servers use to communicate.

**HTTP Methods**:

```
GET    /api/devices           → Get a list of devices
POST   /api/devices           → Create a new device
PUT    /api/devices/123       → Update device 123
DELETE /api/devices/123       → Delete device 123
```

**HTTP Status Codes**:

- `200` = Success! ✅
- `404` = Not found ❌
- `500` = Server error ❌

**Resources**:

- 📺 Video: [HTTP Explained](https://www.youtube.com/watch?v=iYM2zFP3Zn0)
- 📖 Guide: [MDN: HTTP Methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods)

### 3. **Request-Response Cycle**

**What it is**: The flow of data between client and server.

```
1. User types in search box
2. Frontend sends HTTP request to backend with search term
3. Backend processes the search
4. Backend sends back JSON response with results
5. Frontend displays results in UI
```

**Resources**:

- 📺 Video: [Request-Response Cycle](https://www.youtube.com/watch?v=4sD0-o2Tzqo)

---

## Frontend (React) Concepts

### 1. **React Basics**

**What it is**: A JavaScript library for building user interfaces.

**Why use React?**

- Reusable components
- Reactive updates (when data changes, UI updates automatically)
- Easier to manage large UIs

**Resources**:

- 📺 Video: [React Explained (2024)](https://www.youtube.com/watch?v=CgkZ7MvmeGw)
- 📖 Tutorial: [React Official Docs](https://react.dev)
- 🎮 Interactive: [React Interactive Tutorial](https://react-tutorial.app/)

### 2. **Components**

**What it is**: Reusable pieces of UI.

**Example**:

```tsx
function SearchButton() {
  return <button>Search</button>;
}

// Use it multiple times
<SearchButton />
<SearchButton />
```

**Real analogy**: Like LEGO blocks—you build reusable pieces and combine them.

**Resources**:

- 📺 Video: [React Components](https://www.youtube.com/watch?v=u-OmVr_fF_c)
- 📖 Tutorial: [React Components Guide](https://react.dev/learn/your-first-component)

### 3. **JSX (JavaScript XML)**

**What it is**: HTML-like syntax inside JavaScript.

```tsx
// JSX (looks like HTML)
const greeting = <div>Hello, {name}!</div>;

// Compiles to JavaScript
const greeting = React.createElement("div", null, `Hello, ${name}!`);
```

**Resources**:

- 📺 Video: [JSX Explained](https://www.youtube.com/watch?v=7fXW7kICv8s)
- 📖 Tutorial: [React JSX](https://react.dev/learn/writing-markup-with-jsx)

### 4. **State and Props**

**State**: Data that can change

```tsx
const [count, setCount] = useState(0); // State that can change
setCount(count + 1); // Update state
```

**Props**: Data passed from parent to child component

```tsx
function DeviceCard(props) {
  return <div>{props.deviceName}</div>;
}

// Use it with props
<DeviceCard deviceName="iPhone 15" />;
```

**Resources**:

- 📺 Video: [React State and Props](https://www.youtube.com/watch?v=IrPR0d8xr4E)
- 📖 Tutorial: [State and Props Guide](https://react.dev/learn/passing-props-to-a-component)

### 5. **Hooks**

**What it is**: Functions that let you use React features.

**Common Hooks**:

```tsx
import { useState, useEffect } from "react";

// useState: Manage state
const [name, setName] = useState("John");

// useEffect: Run code after render
useEffect(() => {
  console.log("Component loaded!");
}, []);
```

**Resources**:

- 📺 Video: [React Hooks Explained](https://www.youtube.com/watch?v=O6P86uwfdR0)
- 📖 Tutorial: [React Hooks Guide](https://react.dev/reference/react)

### 6. **TypeScript**

**What it is**: JavaScript with type safety (prevents errors).

```typescript
// JavaScript (no types)
function add(a, b) {
  return a + b;
}

// TypeScript (with types)
function add(a: number, b: number): number {
  return a + b;
}
```

**Resources**:

- 📺 Video: [TypeScript for Beginners](https://www.youtube.com/watch?v=ahCwqrQlsxA)
- 📖 Tutorial: [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/)

### 7. **Redux (State Management)**

**What it is**: A way to manage app-wide data/state.

**Without Redux**: Data flows through many components (messy)
**With Redux**: Centralized data store (clean)

```typescript
// Redux workflow:
1. Component dispatches action
2. Reducer processes action
3. Store updates
4. Components re-render with new data
```

**Resources**:

- 📺 Video: [Redux Explained](https://www.youtube.com/watch?v=1QrsErMyMsk)
- 📖 Tutorial: [Redux Documentation](https://redux.js.org/)
- 📺 Video: [Redux Toolkit (Modern Redux)](https://www.youtube.com/watch?v=bbkBuqC1rQU)

### 8. **Material-UI (Component Library)**

**What it is**: Pre-built, beautiful React components.

Instead of building buttons, inputs, cards from scratch, we use Material-UI components.

```tsx
import { Button, TextField, Card } from '@mui/material';

<Button variant="contained">Click me</Button>
<TextField label="Search" />
<Card>Content</Card>
```

**Resources**:

- 📖 Documentation: [Material-UI Official Docs](https://mui.com/)
- 🎨 Component Gallery: [MUI Components](https://mui.com/material-ui/all-components/)

---

## Backend (Python/FastAPI) Concepts

### 1. **Python Basics**

**What it is**: A beginner-friendly programming language used for servers.

**Why Python?**

- Easy to read and learn
- Great for web development
- Large community and libraries

**Resources**:

- 📺 Video: [Python in 100 Seconds](https://www.youtube.com/watch?v=x7X9w_GIm1s)
- 📖 Tutorial: [Python for Beginners](https://www.python.org/about/gettingstarted/)
- 📚 Book: [Automate the Boring Stuff with Python](https://automatetheboringstuff.com/)

### 2. **FastAPI Framework**

**What it is**: A modern Python web framework for building APIs quickly.

**Simple Example**:

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/devices")
def get_devices():
    return {"devices": ["iPhone", "Pixel"]}
```

When someone visits `/devices`, they get back the devices list!

**Resources**:

- 📺 Video: [FastAPI Full Course](https://www.youtube.com/watch?v=VQJQfPtkWGs)
- 📖 Tutorial: [FastAPI Official Tutorial](https://fastapi.tiangolo.com/tutorial/)

### 3. **Decorators (@)**

**What it is**: A function that modifies another function.

```python
@app.get("/devices")  # This is a decorator
def get_devices():
    return devices

# Tells FastAPI: "When someone requests GET /devices, run this function"
```

**Resources**:

- 📺 Video: [Python Decorators Explained](https://www.youtube.com/watch?v=r7Dtus7N4pI)
- 📖 Tutorial: [Real Python: Decorators](https://realpython.com/primer-on-python-decorators/)

### 4. **Pydantic Models**

**What it is**: A way to validate data and ensure it's in the right format.

```python
from pydantic import BaseModel

class Device(BaseModel):
    device_id: str
    name: str
    status: str

# Pydantic checks:
# - device_id must be a string
# - name must be a string
# - status must be a string
```

**Resources**:

- 📺 Video: [Pydantic Tutorial](https://www.youtube.com/watch?v=PfqRvmulhDI)
- 📖 Documentation: [Pydantic Official Docs](https://docs.pydantic.dev/)

### 5. **HTTP Methods in FastAPI**

**What it is**: Different ways to interact with the API.

```python
@app.get("/devices")        # Retrieve devices
@app.post("/devices")       # Create a device
@app.put("/devices/{id}")   # Update a device
@app.delete("/devices/{id}") # Delete a device
```

**Resources**:

- 📖 Tutorial: [FastAPI HTTP Methods](https://fastapi.tiangolo.com/tutorial/first-steps/)

### 6. **Async/Await**

**What it is**: Code that doesn't wait for slow operations.

```python
# Without async (slow)
result1 = call_jira_api()      # Wait for result
result2 = call_airtable_api()  # Wait for result

# With async (fast - runs in parallel)
async def search():
    result1 = await call_jira_api()      # Start request
    result2 = await call_airtable_api()  # Start request simultaneously
    return [result1, result2]
```

**Benefit**: When calling multiple sources, we can call them all at once instead of waiting for each one.

**Resources**:

- 📺 Video: [Python Async/Await](https://www.youtube.com/watch?v=2IW6Ep6DCU4)
- 📖 Tutorial: [Real Python: Async IO](https://realpython.com/async-io-python/)

### 7. **Dependencies and Middleware**

**What it is**: Code that runs before or after API requests.

**Example**: Check if user has permission before processing request.

**Resources**:

- 📖 Tutorial: [FastAPI Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/)

---

## Advanced Topics

### 1. **Authentication & JWT**

**What it is**: Verifying that a user is who they claim to be.

**JWT (JSON Web Token)**: A token that proves authentication.

```
User logs in → Server gives JWT → User sends JWT with requests → Server verifies JWT
```

**Resources**:

- 📺 Video: [JWT Explained](https://www.youtube.com/watch?v=7Q17ubqLfaM)
- 📖 Article: [JWT Introduction](https://jwt.io/introduction)

### 2. **CORS (Cross-Origin Resource Sharing)**

**What it is**: Allows frontend and backend to communicate across different domains.

```python
# Without CORS: Frontend can't talk to backend
# With CORS: Frontend and backend can talk
app.add_middleware(CORSMiddleware, ...)
```

**Resources**:

- 📺 Video: [CORS Explained](https://www.youtube.com/watch?v=PNtFSVU-YNE)
- 📖 Article: [MDN: CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS)

### 3. **Databases**

**What it is**: Permanent storage for data.

**Types**:

- **SQL** (Structured): Tables and rows (PostgreSQL, MySQL)
- **NoSQL** (Unstructured): JSON documents (MongoDB)

**Resources**:

- 📺 Video: [Databases 101](https://www.youtube.com/watch?v=oeYBdghaIjc)
- 📖 Tutorial: [SQL for Beginners](https://www.w3schools.com/sql/)

### 4. **Docker & Containerization**

**What it is**: Package your app in a container that runs anywhere.

**Why?** "It works on my machine!" → Docker ensures it works everywhere.

**Resources**:

- 📺 Video: [Docker for Beginners](https://www.youtube.com/watch?v=17Bl31lcPPA)
- 📖 Tutorial: [Docker Official Getting Started](https://docs.docker.com/get-started/)

### 5. **Git & Version Control**

**What it is**: Tracking code changes and collaborating with others.

**Key Concepts**:

- `git add`: Stage changes
- `git commit`: Save changes
- `git push`: Send to GitHub
- `git pull`: Get latest changes

**Resources**:

- 📺 Video: [Git & GitHub for Beginners](https://www.youtube.com/watch?v=RGOj5yH7evk)
- 📖 Tutorial: [Git Official Tutorial](https://git-scm.com/docs/gittutorial)

---

## Learning Path Recommendation

### 🟢 **Level 1: Absolute Beginner (Week 1-2)**

Start here if you're completely new to programming.

1. ✅ Watch: [Python Fundamentals](https://www.youtube.com/watch?v=VchuKL44s6E) (3 hours)
2. ✅ Learn: Variables, Data Types, Functions
3. ✅ Practice: Write 5 simple Python programs
4. ✅ Understand: What APIs do ([APIs Explained](https://www.youtube.com/watch?v=s7wmiS2mSXY))

**Checkpoint**: Can you write a Python function that takes a device name and returns formatted text?

---

### 🟡 **Level 2: Intermediate (Week 3-4)**

Getting comfortable with core concepts.

1. ✅ Watch: [Python Classes & OOP](https://www.youtube.com/watch?v=wfcWRAxRVBA) (2 hours)
2. ✅ Learn: Classes, Objects, Methods
3. ✅ Watch: [HTTP & REST APIs](https://www.youtube.com/watch?v=iYM2zFP3Zn0) (20 min)
4. ✅ Watch: [FastAPI Tutorial](https://www.youtube.com/watch?v=VQJQfPtkWGs) (1 hour)
5. ✅ Build: Simple FastAPI endpoint that returns device data

**Checkpoint**: Can you create a FastAPI app with 2-3 endpoints?

---

### 🔴 **Level 3: Advanced (Week 5-6)**

Understanding this project's architecture.

1. ✅ Watch: [Async/Await in Python](https://www.youtube.com/watch?v=2IW6Ep6DCU4) (1 hour)
2. ✅ Read: Project code with comments
3. ✅ Watch: [React Fundamentals](https://www.youtube.com/watch?v=CgkZ7MvmeGw) (2 hours)
4. ✅ Watch: [Redux State Management](https://www.youtube.com/watch?v=1QrsErMyMsk) (1 hour)
5. ✅ Watch: [TypeScript Basics](https://www.youtube.com/watch?v=ahCwqrQlsxA) (1 hour)

**Checkpoint**: Can you trace a search request from frontend to backend?

---

### 🚀 **Level 4: Expert (Week 7+)**

Mastering the project and contributing.

1. ✅ Watch: [Git & GitHub Workflow](https://www.youtube.com/watch?v=RGOj5yH7evk) (1 hour)
2. ✅ Watch: [Docker Essentials](https://www.youtube.com/watch?v=17Bl31lcPPA) (1.5 hours)
3. ✅ Study: How federated search works
4. ✅ Study: Performance optimization
5. ✅ Make your first contribution!

**Checkpoint**: Can you modify the search API to handle new filter types?

---

## How to Use This Guide

### 📚 **As You Read Code**

When you encounter something unfamiliar:

1. Find the concept in this guide
2. Watch the recommended video
3. Read the tutorial
4. Apply it in practice

### 🎯 **For Hands-On Learning**

1. Pick a concept
2. Watch the video
3. Follow along with code examples
4. Modify examples to understand better
5. Test your understanding

### 💡 **Pro Tips**

- **Type along**: Don't just watch videos; type the code yourself
- **Experiment**: Break things and fix them to learn
- **Ask questions**: Use Stack Overflow, Reddit, or ChatGPT
- **Read error messages**: They tell you what went wrong
- **Take breaks**: Your brain needs time to process

---

## Project-Specific Learning

### Understanding the Search Flow

After completing Level 2, you're ready to understand how this project works:

```
1. User enters search term in React component
2. Redux action dispatches the search
3. Frontend calls API: POST /api/v1/search
4. FastAPI receives request
5. Backend queries JIRA and Airtable adapters IN PARALLEL
6. Results aggregated and deduplicated
7. Response sent back as JSON
8. Redux state updates
9. React components re-render with results
```

### Reading Code With Comments

Each file has comments explaining:

- **What** the code does
- **Why** it's structured this way
- **How** to modify it

Start with:

1. `backend/app/main.py` - Application entry point
2. `backend/app/services/search_service.py` - Core search logic
3. `frontend/src/pages/SearchPage.tsx` - UI component
4. `frontend/src/state/slices/searchSlice.ts` - State management

---

## Additional Resources

### 🌍 **Free Learning Platforms**

- [freeCodeCamp](https://www.freecodecamp.org/) - Comprehensive courses
- [Codecademy](https://www.codecademy.com/) - Interactive learning
- [W3Schools](https://www.w3schools.com/) - Reference guides
- [MDN Web Docs](https://developer.mozilla.org/) - Web development docs
- [Real Python](https://realpython.com/) - Python tutorials

### 👥 **Community Help**

- [Stack Overflow](https://stackoverflow.com/) - Q&A for code issues
- [Reddit r/learnprogramming](https://www.reddit.com/r/learnprogramming/) - Community support
- [Dev.to](https://dev.to/) - Developer blogs and articles

### 🛠️ **Developer Tools**

- [Visual Studio Code](https://code.visualstudio.com/) - Code editor
- [Postman](https://www.postman.com/) - API testing
- [GitHub Desktop](https://desktop.github.com/) - Git UI

---

## Quick Reference

### Python Concepts

| Concept      | Use Case              |
| ------------ | --------------------- |
| Variables    | Store data            |
| Lists        | Store multiple items  |
| Dictionaries | Store key-value pairs |
| Functions    | Reuse code            |
| Classes      | Organize related code |
| Loops        | Repeat actions        |
| Conditionals | Make decisions        |

### Web Concepts

| Concept  | Purpose                |
| -------- | ---------------------- |
| HTTP     | Communication protocol |
| REST     | API design pattern     |
| JSON     | Data format            |
| API      | Program communication  |
| Frontend | User interface         |
| Backend  | Server logic           |

### React Concepts

| Concept    | Use                     |
| ---------- | ----------------------- |
| Components | Building blocks         |
| Props      | Pass data to components |
| State      | Data that can change    |
| Hooks      | Use React features      |
| Redux      | Manage app state        |
| JSX        | HTML in JavaScript      |

---

## Final Thoughts

Learning programming is a journey, not a sprint. **It's completely normal to feel confused at first.** Every expert was once a beginner.

**The key is**:

1. ✅ Be patient with yourself
2. ✅ Practice regularly
3. ✅ Build projects
4. ✅ Ask for help
5. ✅ Never stop learning

You've got this! 🚀

---

## Next Steps

1. **Start with Level 1** concepts
2. **Read through commented code**
3. **Run the project** and see it in action
4. **Modify small things** (change colors, text, labels)
5. **Ask questions** when stuck
6. **Gradually take on bigger tasks**

Happy learning! If you have questions, reach out to the team or open an issue on GitHub.

---

**Last Updated**: February 2026
**Project**: Device Management Search Tool
**For**: New Developers & Programming Beginners
