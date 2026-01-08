# Conda QA Framework Demo

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Node.js](https://img.shields.io/badge/Node.js-18+-green.svg)](https://nodejs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104-009688.svg)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18-61DAFB.svg)](https://reactjs.org/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.0-3178C6.svg)](https://www.typescriptlang.org/)
[![Tests](https://img.shields.io/badge/tests-19%20passed-success)](docs/TEST_PLAN.md)
[![Coverage](https://img.shields.io/badge/test%20layers-4%20complete-blue)](docs/TEST_CASES.md)
[![Playwright](https://img.shields.io/badge/Playwright-E2E-45ba4b.svg)](https://playwright.dev/)
[![Pytest](https://img.shields.io/badge/Pytest-API%20%26%20CLI-0A9EDC.svg)](https://pytest.org/)
[![Locust](https://img.shields.io/badge/Locust-Performance-00C853.svg)](https://locust.io/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![AI](https://img.shields.io/badge/Built%20with-AI%20Assistance-FF6F00.svg)](docs/AI_COMPONENTS.md)

**A comprehensive QA automation demonstration featuring an AI-powered Iris species prediction application with 19 automated tests across 4 testing layers.**

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Architecture](#-architecture)
- [Quick Start](#-quick-start)
- [Usage Options](#-usage-options)
- [Testing Framework](#-testing-framework)
- [Technology Stack](#️-technology-stack)
- [Documentation](#-documentation)
- [Troubleshooting](#-troubleshooting)
- [Learning Outcomes](#-learning-outcomes)

---

## 🎯 Overview

This project demonstrates **professional QA automation best practices** for an AI/ML web application. Built as a portfolio piece for QA Automation Engineer roles, it showcases:

- ✅ **Full-stack development** with FastAPI backend and React frontend
- ✅ **Machine learning integration** with scikit-learn RandomForestClassifier
- ✅ **Comprehensive test automation** across 4 layers (API, E2E, CLI, Performance)
- ✅ **Production-ready documentation** with test plans, test cases, and architecture diagrams
- ✅ **Modern development practices** including TypeScript, async/await, and AI-assisted coding

**Use Case**: Predict Iris flower species (setosa, versicolor, or virginica) from four measurements using a trained ML model.

---

## ✨ Features

### Application Features
- 🌸 **AI-Powered Predictions**: RandomForestClassifier trained on the classic Iris dataset
- 🎨 **Modern React UI**: Clean, responsive interface with real-time validation
- ⚡ **Fast API Backend**: FastAPI with automatic OpenAPI documentation
- 🖥️ **CLI Interface**: Command-line tool for scriptable predictions without web server
- 🔄 **Real-time Updates**: Instant feedback with loading states and error handling

### Testing Features
- 🧪 **19 Automated Tests**: Complete coverage across all critical paths
- 📊 **4 Testing Layers**: API, E2E, CLI, and Performance testing
- 🎯 **Test Traceability**: All tests mapped to documented test cases with IDs
- 📈 **Performance Metrics**: Load testing with Locust showing throughput and latency
- 🔍 **E2E Browser Testing**: Playwright-based UI testing with multiple scenarios

---

## 🏗️ Architecture

### System Architecture

```mermaid
graph TB
    subgraph "Frontend Layer"
        UI[React UI<br/>Port 3000]
    end
    
    subgraph "Backend Layer"
        API[FastAPI Server<br/>Port 8001]
        Model[RandomForest<br/>Model]
    end
    
    subgraph "CLI Layer"
        CLI[Command Line<br/>Interface]
    end
    
    subgraph "Testing Layer"
        E2E[Playwright<br/>E2E Tests]
        APITest[Pytest<br/>API Tests]
        CLITest[Pytest<br/>CLI Tests]
        Perf[Locust<br/>Performance]
    end
    
    UI -->|HTTP POST| API
    CLI -->|Direct Call| Model
    API -->|Prediction| Model
    
    E2E -->|Browser Automation| UI
    APITest -->|HTTP Requests| API
    CLITest -->|Subprocess| CLI
    Perf -->|Load Simulation| API
    
    style UI fill:#61DAFB
    style API fill:#009688
    style Model fill:#FF6F00
    style CLI fill:#4CAF50
```

Data Flow
``` bash
sequenceDiagram
    participant User
    participant Frontend
    participant Backend
    participant ML Model
    
    User->>Frontend: Enter measurements
    Frontend->>Frontend: Validate input
    Frontend->>Backend: POST /predict
    Backend->>Backend: Validate schema
    Backend->>ML Model: predict(features)
    ML Model-->>Backend: prediction, confidence
    Backend-->>Frontend: JSON response
    Frontend-->>User: Display species
```

## Component Breakdown

| Component | Technology | Port | Purpose |
|-----------|-----------|------|---------|
| Frontend | React 18 + TypeScript | 3000 | User interface, form validation |
| Backend | FastAPI + Uvicorn | 8001 | REST API, model serving |
| ML Model | scikit-learn | N/A | Iris species classification |
| CLI Tool | Python argparse | N/A | Command-line predictions |
| API Tests | pytest + requests | N/A | Backend validation |
| E2E Tests | Playwright | N/A | Browser automation |
| CLI Tests | pytest + subprocess | N/A | CLI validation |
| Load Tests | Locust | 8089 | Performance testing |

## 🚀 Quick Start

Prerequisites
Ensure you have the following installed:

Python 3.9+ (Download)
Node.js 18+ (Download)
Git (Download)

Installation
1. Clone the repository:
``` bash
git clone https://github.com/yourusername/conda-qa-framework.git
cd conda-qa-framework
```
2. Set up the backend:
``` bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
cd backend
pip install -r requirements.txt
cd ..
```
3. Set up the frontend:
``` bash
cd frontend
npm install
cd ..
```
4. Install Playwright browsers (for E2E tests):

``` bash
cd frontend
npx playwright install chromium
cd ..
```
🖥️ Usage Options
Option 1: Web Application (Full Stack)
Terminal 1 - Start Backend:
``` bash
cd backend
source ../venv/bin/activate  # Windows: ..\venv\Scripts\activate
python main.py
# Server running at: http://127.0.0.1:8001
```
Terminal 2 - Start Frontend:

``` bash
cd frontend
npm start
# Browser opens automatically at: http://localhost:3000
```
Usage:

Open http://localhost:3000 in your browser
Enter the four Iris measurements:
Sepal Length (cm)
Sepal Width (cm)
Petal Length (cm)
Petal Width (cm)
Click "Predict" to see the species prediction
Example Input:

``` bash
Sepal Length: 5.1
Sepal Width: 3.5
Petal Length: 1.4
Petal Width: 0.2
```
Expected Output:

``` bash
Predicted Species: setosa
Class: 0
Confidence: 98.5%
```
Option 2: CLI Tool (No Web Server)
Use the command-line interface for quick predictions:
``` bash
cd backend
source ../venv/bin/activate  # Windows: ..\venv\Scripts\activate

# Positional arguments (fastest)
python cli.py 5.1 3.5 1.4 0.2
# Output: Predicted Species: setosa
#         Confidence: 98.50%

# Named arguments (self-documenting)
python cli.py --sepal-length 6.3 --sepal-width 2.5 --petal-length 5.0 --petal-width 1.9
# Output: Predicted Species: virginica
#         Confidence: 95.20%

# JSON output (for scripting/automation)
python cli.py 5.1 3.5 1.4 0.2 --json
# Output: {
#   "species": "setosa",
#   "confidence": 0.985,
#   "measurements": {
#     "sepal_length": 5.1,
#     "sepal_width": 3.5,
#     "petal_length": 1.4,
#     "petal_width": 0.2
#   }
# }

# Get help
python cli.py --help
```
Option 3: API Only (for Integration)

``` bash
# Start backend only
cd backend
python main.py

# Make API requests
curl -X POST http://127.0.0.1:8001/predict \
  -H "Content-Type: application/json" \
  -d '{"sepal_length":5.1,"sepal_width":3.5,"petal_length":1.4,"petal_width":0.2}'

# View interactive API docs
open http://127.0.0.1:8001/docs
```
🧪 Testing Framework
Test Coverage Summary
Test Layer	Tests	Status	Purpose
API Tests	4	✅ 100%	Backend endpoint validation
CLI Tests	6	✅ 100%	Command-line interface testing
E2E Tests	6	✅ 100%	Full user journey validation
Performance	3 scenarios	✅ 100%	Load and stress testing
Total	19 tests	✅ All Passing	Complete coverage
Running Tests
Prerequisites: Backend must be running for E2E and Performance tests.

1. API Tests (Backend Validation)
``` bash
cd backend
source ../venv/bin/activate
pytest tests/test_api.py -v

# Expected output:
# test_api1_valid_prediction ..................... PASSED
# test_api2_missing_field ........................ PASSED
# test_api3_invalid_type ......................... PASSED
# test_api4_extra_field .......................... PASSED
# ======================== 4 passed in 0.23s ========================
```
What's Tested:

✅ Valid prediction requests return 200 OK
✅ Missing fields return 422 Unprocessable Entity
✅ Invalid data types are rejected
✅ Extra fields are ignored gracefully
2. CLI Tests (Command-Line Validation)
``` bash
cd backend
pytest tests/test_cli.py -v

# See actual CLI output during tests:
pytest tests/test_cli.py -v -s

# Expected output:
# test_cli1_valid_positional_args ................ PASSED
# test_cli2_valid_named_args ..................... PASSED
# test_cli3_json_output .......................... PASSED
# test_cli4_missing_arguments .................... PASSED
# test_cli5_invalid_values ....................... PASSED
# test_cli6_help_message ......................... PASSED
# ======================== 6 passed in 0.45s ========================
```
What's Tested:

✅ Positional and named arguments work
✅ JSON output format is valid
✅ Missing arguments show helpful errors
✅ Invalid values are rejected
✅ Help documentation is accessible
3. E2E Tests (Browser Automation)
Start both servers first:
``` bash
# Terminal 1: Backend
cd backend
python main.py

# Terminal 2: Frontend  
cd frontend
npm start

# Terminal 3: Run tests
cd frontend
npx playwright test

# Run with visible browser:
npx playwright test --headed

# Interactive debugging:
npx playwright test --debug

# Expected output:
# Running 6 tests using 1 worker
#   ✓ [chromium] › irisForm.e2e.spec.ts:8:1 › FE1: Submit valid form
#   ✓ [chromium] › irisForm.e2e.spec.ts:25:1 › FE2: Submit with missing value
#   ✓ [chromium] › irisForm.e2e.spec.ts:42:1 › FE3: Backend down
#   ✓ [chromium] › irisForm.e2e.spec.ts:59:1 › FE4: Invalid data type
#   ✓ [chromium] › irisForm.e2e.spec.ts:76:1 › FE5: API returns error
#   ✓ [chromium] › irisForm.e2e.spec.ts:93:1 › FE6: UI responsiveness
#   6 passed (12.3s)
```
What's Tested:

✅ Valid form submission and result display
✅ Client-side validation prevents empty submissions
✅ Error handling when backend is down
✅ Browser validation for input types
✅ API error responses show user-friendly messages
✅ UI remains functional on different screen sizes
4. Performance Tests (Load Testing)
Interactive Mode (Web UI):
``` bash
cd backend
source ../venv/bin/activate
locust

# Then:
# 1. Open http://localhost:8089
# 2. Number of users: 10
# 3. Spawn rate: 1
# 4. Host: http://127.0.0.1:8001
# 5. Click "Start swarming"
# 6. Monitor metrics for 2 minutes
# 7. Click "Stop" when done
```
Headless Mode (Automated):

``` bash
cd backend
locust --host=http://127.0.0.1:8001 --headless --users 10 --spawn-rate 1 --run-time 2m

# Expected output:
# Type     Name               # reqs      # fails |    Avg     Min     Max    Med |   req/s
# --------|--------------------|---------|--------|---------|--------|--------|--------|--------
# POST     /predict             1200     0(0.00%) |     45      12     156     42 |    10.0
```
What's Measured:

✅ Requests per second (throughput)
✅ Response time percentiles (median, 95th, 99th)
✅ Failure rate under load
✅ System stability during sustained traffic
Expected Performance (10 concurrent users):

Median Response Time: 40-50ms
95th Percentile: <100ms
Throughput: 5-10 requests/second
Failure Rate: 0%
Test Documentation
For detailed test specifications, see:

📋 Test Plan - Overall testing strategy
📝 Test Cases - Detailed test case specifications with IDs
🤖 AI Components - ML model and AI development documentation

🛠️ Technology Stack
Backend
FastAPI - Modern Python web framework
scikit-learn - Machine learning (RandomForestClassifier)
Uvicorn - ASGI server
Pydantic - Data validation
pytest - Testing framework
Locust - Performance/load testing
Frontend
React 18 - UI library
TypeScript - Type-safe JavaScript
Create React App - Build tooling
Playwright - E2E browser testing
Development Tools
Python 3.9+ - Backend runtime
Node.js 18+ - Frontend runtime
Git - Version control
AI-Assisted Development - Claude (Anthropic), Cursor
Testing Tools Matrix
Tool	Purpose	Test Count	Documentation
pytest	API + CLI testing	10 tests	pytest.org
Playwright	E2E browser testing	6 tests	playwright.dev
Locust	Performance/load testing	3 scenarios	locust.io
requests	HTTP client for API tests	N/A	requests.readthedocs.io

📖 Documentation
Project Documentation
📘 README.md - This file (project overview)
📋 TEST_PLAN.md - Comprehensive test strategy (11 sections)
📝 TEST_CASES.md - Detailed test specifications (19 test cases)
🤖 AI_COMPONENTS.md - ML model and AI development
API Documentation
🔗 Interactive Docs: http://127.0.0.1:8001/docs (when backend running)
📄 OpenAPI Schema: http://127.0.0.1:8001/openapi.json
Code Documentation
All test files include comprehensive inline documentation:

test_api.py - API test suite
test_cli.py - CLI test suite (detailed docstrings)
irisForm.e2e.spec.ts - E2E test suite

🐛 Troubleshooting
Common Issues and Solutions
Tests Failing?
Problem: API or E2E tests fail with connection errors

Solutions:
``` bash
# ✅ 1. Verify backend is running
curl http://127.0.0.1:8001/docs
# Should return HTML, not connection error

# ✅ 2. Verify frontend is running (for E2E tests only)
curl http://localhost:3000
# Should return HTML

# ✅ 3. Check virtual environment is activated
which python  # Should show: /path/to/conda-qa-framework/venv/bin/python
```

CORS Errors?
Problem: Frontend shows "CORS policy" errors in browser console

Solutions:
``` bash
# ✅ 1. Restart backend to reload CORS middleware
cd backend
python main.py

# ✅ 2. Clear browser cache or use incognito mode

# ✅ 3. Verify backend logs show CORS middleware loaded:
# INFO:     Application startup complete.
```

Port Already in Use?
Problem: "Address already in use" error

Solutions:
``` bash
# ✅ 1. Find process using port 8001
lsof -i :8001  # macOS/Linux
netstat -ano | findstr :8001  # Windows

# ✅ 2. Kill the process
kill -9 <PID>  # macOS/Linux
taskkill /PID <PID> /F  # Windows

# ✅ 3. Or use a different port
cd backend
uvicorn main:app --port 8002
# Remember to update frontend API_URL to http://127.0.0.1:8002
```

Model File Missing?
Problem: CLI tests fail with "Model file 'iris_model.pkl' not found"

Solution:
``` bash
# ✅ Start backend once to generate model
cd backend
python main.py
# Wait for "Application startup complete"
# Press Ctrl+C
# Model file now exists at backend/iris_model.pkl
```

Playwright Tests Fail?
Problem: "Executable doesn't exist" or browser not found

Solution:

Python Virtual Environment Issues?
Problem: "ModuleNotFoundError" or wrong Python version

Solutions:
``` bash
# ✅ 1. Verify virtual environment is activated
# You should see (venv) in your terminal prompt

# ✅ 2. If not activated:
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate  # Windows

# ✅ 3. Verify Python version
python --version  # Should be 3.9 or higher

# ✅ 4. Reinstall dependencies
pip install -r backend/requirements.txt
```

Getting Help
If issues persist:

Check TEST_PLAN.md Section 7: Risks and Mitigations
Review backend logs for error messages
Open browser DevTools console for frontend errors
Verify all prerequisites are installed correctly


🎓 Learning Outcomes
This project demonstrates proficiency in:

QA Automation
✅ Multi-layer testing strategy (API, E2E, CLI, Performance)
✅ Test automation frameworks (pytest, Playwright, Locust)
✅ Test case documentation with traceability and IDs
✅ Performance testing with metrics analysis
Software Development
✅ Full-stack development (Python backend, TypeScript frontend)
✅ RESTful API design with FastAPI and OpenAPI
✅ Modern frontend with React 18 and TypeScript
✅ Asynchronous programming and state management
AI/ML Integration
✅ Machine learning deployment (scikit-learn model serving)
✅ AI-assisted development (Claude, Cursor)
✅ Model validation and prediction testing
DevOps & Best Practices
✅ Environment management (virtual environments, dependencies)
✅ Documentation standards (comprehensive README, test plans)
✅ Code quality (linting, type checking, validation)
✅ Version control (Git, GitHub)
Communication & Documentation
✅ Technical writing (clear, structured documentation)
✅ Diagram creation (Mermaid for architecture visualization)
✅ Test reporting (metrics, results, analysis)
✅ User guidance (setup instructions, troubleshooting)

--
👤 Author
Carolina Steadham
QA Automation Engineer Portfolio Project
January 2026

Contact:

GitHub: @carosteadham
LinkedIn: Carolina Steadham
Purpose: Demonstrate comprehensive QA automation skills for Anaconda QA Automation Engineer role
--

📝 License
MIT License

Copyright (c) 2026 Carolina Steadham

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

--
🙏 Acknowledgments
AI Assistance: Built with Claude (Anthropic) and Cursor IDE
Datasets: Iris dataset from scikit-learn
Communities: FastAPI, React, pytest, and Playwright communities
Inspiration: Modern QA automation best practices
--

📊 Project Statistics
Lines of Code: ~2,500+ (Python + TypeScript)
Test Coverage: 19 automated tests across 4 layers
Documentation: 4 comprehensive markdown files
Development Time: ~40 hours (including testing and documentation)
Technologies Used: 15+ frameworks and tools
--

⭐ If this project helped you learn or showcased useful QA practices, please consider starring it on GitHub!

🔗 View on GitHub

