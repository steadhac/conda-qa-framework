# Test Cases: Conda QA Framework Demo

This document provides comprehensive test case specifications for the Conda QA Framework Demo. Each section covers a different testing layer: API (backend validation), Frontend (user interface), CLI (command-line tool), and Performance (load testing).

**Testing Philosophy**: This framework demonstrates a complete quality assurance strategy, testing the application from multiple perspectives to ensure reliability, usability, and performance.

---

## Table of Contents

1. [API Test Cases](#api-test-cases)
2. [Frontend Test Cases](#frontend-test-cases)
3. [CLI Test Cases](#cli-test-cases)
4. [Performance Test Cases](#performance-test-cases)
5. [Test Summary](#test-summary)

---

## API Test Cases

### What Are API Tests?

API tests validate the **backend endpoints** directly, bypassing the user interface. These tests ensure:
- ✅ The prediction endpoint accepts valid requests and returns correct responses
- ✅ Invalid data is rejected with appropriate error codes
- ✅ Input validation works correctly
- ✅ Error handling is robust

**Technology**: pytest with Python `requests` library  
**Test File**: [`backend/tests/test_api.py`](../backend/tests/test_api.py)

---

### Running API Tests
```bash
cd backend
pytest tests/test_api.py -v
```

---

### Test Case Specifications

| ID | Description | Steps | Expected Result | Notes |
|----|-------------|-------|-----------------|-------|
| **API1** | Valid prediction request | 1. Send POST to `/predict` with all four valid Iris features as floats<br>2. Example: `{"sepal_length":5.1,"sepal_width":3.5,"petal_length":1.4,"petal_width":0.2}` | **200 OK**, JSON with `prediction` and `class_name` | **Purpose**: Confirms model returns valid predictions for correct input<br>**Why It Matters**: This is the happy path - the core functionality that must always work |
| **API2** | Missing feature field | 1. Send POST to `/predict` with one or more fields missing<br>2. Example: omit `"petal_width"` | **422 Unprocessable Entity** | **Purpose**: Ensures API validates required fields and rejects incomplete input<br>**Why It Matters**: Prevents ML model errors from invalid feature arrays |
| **API3** | Invalid data type | 1. Send POST to `/predict` with a string instead of a float<br>2. Example: `"sepal_length": "not_a_float"` | **422 Unprocessable Entity** | **Purpose**: Ensures API enforces correct data types for all fields<br>**Why It Matters**: Type validation prevents runtime errors and garbage predictions |
| **API4** | Extra/unexpected field | 1. Send POST to `/predict` with all required fields plus an extra field<br>2. Example: add `"extra_field": 123` | **200 OK**, valid prediction | **Purpose**: Verifies API is resilient to additional fields<br>**Why It Matters**: Makes API more flexible and backward-compatible with client changes |

---

### Understanding HTTP Status Codes

| Code | Meaning | When It Occurs |
|------|---------|----------------|
| **200 OK** | Success | Request succeeded, prediction returned |
| **422 Unprocessable Entity** | Validation Failed | Request syntax is valid, but data validation failed (wrong type, missing field) |
| **500 Internal Server Error** | Server Error | Server-side error (should not occur with valid model) |

---

### What These Tests Validate
```python
# API1: Happy path
response = requests.post("http://127.0.0.1:8001/predict", json={
    "sepal_length": 5.1,
    "sepal_width": 3.5,
    "petal_length": 1.4,
    "petal_width": 0.2
})
assert response.status_code == 200
assert "prediction" in response.json()

# API2: Missing field
response = requests.post("http://127.0.0.1:8001/predict", json={
    "sepal_length": 5.1,
    "sepal_width": 3.5,
    "petal_length": 1.4
    # petal_width is missing!
})
assert response.status_code == 422
```

---

## Frontend Test Cases

### What Are E2E (End-to-End) Tests?

E2E tests use Playwright to automate a real browser, simulating how actual users interact with the application. These tests validate:

- ✅ The complete user journey from input to result display
- ✅ Form validation and error messages
- ✅ Integration between frontend and backend
- ✅ UI responsiveness and accessibility

**Technology**: Playwright with TypeScript  
**Test File**: `frontend/tests/e2e/irisForm.e2e.spec.ts`

---

### Running Frontend Tests
```bash
# Terminal 1: Start backend
cd backend
python main.py

# Terminal 2: Start frontend
cd frontend
npm start

# Terminal 3: Run E2E tests
cd frontend
npx playwright test
```

---

### Test Case Specifications

| ID | Description | Steps | Expected Result | Notes |
|----|-------------|-------|-----------------|-------|
| **FE1** | Submit valid form | 1. Navigate to `http://localhost:3000`<br>2. Enter valid values for all four fields<br>3. Click "Predict" | Prediction is displayed, showing the species name and class index | **Purpose**: Confirms end-to-end integration between frontend and backend<br>**What It Tests**: Form submission, API call, result rendering |
| **FE2** | Submit with missing value | 1. Leave one or more fields blank<br>2. Click "Predict" | An error message is shown, and no request is sent to the backend | **Purpose**: Validates frontend form validation prevents incomplete submissions<br>**Why It Matters**: Reduces unnecessary API calls, improves UX |
| **FE3** | Backend down | 1. Stop the backend server<br>2. Enter valid values and click "Predict" | An error message is shown indicating the backend is unavailable or the request failed | **Purpose**: Ensures graceful error handling when backend is unreachable<br>**User Impact**: Users see helpful error instead of infinite loading |
| **FE4** | Invalid data type input | 1. Enter a string or invalid value in a numeric field<br>2. Click "Predict" | An error message is shown, and no request is sent to the backend | **Purpose**: Checks frontend prevents invalid data from being submitted<br>**Note**: HTML5 `type="number"` provides browser-level validation |
| **FE5** | API returns error | 1. (Optional) Simulate backend returning 422 or 500<br>2. Submit form | An error message is shown to the user, indicating the prediction could not be completed | **Purpose**: Ensures robust error handling for unexpected backend responses<br>**Testing Approach**: Can inject network errors via Playwright |
| **FE6** | UI responsiveness | 1. Resize the browser window or use on mobile<br>2. Enter values and submit | The form and results remain usable and readable on different screen sizes | **Purpose**: Confirms basic responsive design and accessibility<br>**Viewports Tested**: Desktop, tablet, mobile |

---

### What E2E Tests Look Like
```typescript
test('FE1: Submit valid form', async ({ page }) => {
  await page.goto('http://localhost:3000');
  
  // Fill form fields
  await page.getByLabel('Sepal Length').fill('5.1');
  await page.getByLabel('Sepal Width').fill('3.5');
  await page.getByLabel('Petal Length').fill('1.4');
  await page.getByLabel('Petal Width').fill('0.2');
  
  // Submit and verify result
  await page.getByRole('button', { name: 'Predict' }).click();
  await expect(page.getByText('setosa')).toBeVisible();
});
```

---

### Why E2E Tests Matter

E2E tests catch integration issues that unit tests miss:

- ✅ CORS configuration problems
- ✅ API endpoint mismatches
- ✅ State management bugs
- ✅ Rendering issues
- ✅ Network error handling

---

## CLI Test Cases

### What Are CLI Tests?

CLI tests validate the command-line interface that allows users to make predictions without starting the web server. These tests use `subprocess` to run CLI commands and verify outputs.

**Technology**: pytest with subprocess  
**Test File**: `backend/tests/test_cli.py`

---

### Running CLI Tests
```bash
cd backend
pytest tests/test_cli.py -v

# See actual CLI output during tests
pytest tests/test_cli.py -v -s
```

---

### Test Case Specifications

| ID | Description | Steps | Expected Result | Notes |
|----|-------------|-------|-----------------|-------|
| **CLI1** | Valid positional arguments | Run: `python cli.py 5.1 3.5 1.4 0.2` | Prediction printed to console | **Purpose**: Tests simplest usage pattern<br>**Output**: `Predicted Species: setosa` |
| **CLI2** | Valid named arguments | Run: `python cli.py --sepal-length 6.3 --sepal-width 2.5 --petal-length 5.0 --petal-width 1.9` | Prediction printed to console | **Purpose**: Tests self-documenting flag-based input<br>**Benefit**: Arguments can be in any order |
| **CLI3** | JSON output mode | Run: `python cli.py 5.1 3.5 1.4 0.2 --json` | Valid JSON with species, confidence, measurements | **Purpose**: Enables automation and integration<br>**Use Case**: Piping to other programs |
| **CLI4** | Missing argument error | Run: `python cli.py 5.1 3.5 1.4` | Usage/help message shown, exit code ≠ 0 | **Purpose**: Validates argument requirements<br>**Error**: "the following arguments are required" |
| **CLI5** | Invalid value validation | Run: `python cli.py -5.1 3.5 1.4 0.2` | Error message, exit code ≠ 0 | **Purpose**: Prevents nonsensical predictions<br>**Error**: "All measurements must be positive" |
| **CLI6** | Help documentation | Run: `python cli.py --help` | Help text with usage examples, exit code = 0 | **Purpose**: Self-documenting tool<br>**Content**: Usage, arguments, examples |

---

### Try the CLI Yourself

Run these commands to see what the tests validate:
```bash
cd backend

# Test 1: Basic prediction
python cli.py 5.1 3.5 1.4 0.2

# Test 2: Named arguments
python cli.py --sepal-length 6.3 --sepal-width 2.5 --petal-length 5.0 --petal-width 1.9

# Test 3: JSON output
python cli.py 5.1 3.5 1.4 0.2 --json

# Test 4: Missing argument (should fail)
python cli.py 5.1 3.5 1.4

# Test 5: Invalid value (should fail)
python cli.py -5.1 3.5 1.4 0.2

# Test 6: Help
python cli.py --help
```

---

### Understanding Test Output

**Why You Don't See Output**: Pytest captures stdout/stderr by default. Tests verify:

- ✅ Exit codes (0 = success, non-zero = error)
- ✅ Output contains expected text ("setosa", "Confidence:")
- ✅ JSON structure is valid
- ✅ Error messages are helpful

**What's Validated:**

| Test | Validates | Success Indicator |
|------|-----------|-------------------|
| CLI1 | Positional args work | Output: "Predicted Species: setosa" |
| CLI2 | Named args work | Output: "Predicted Species: virginica" |
| CLI3 | JSON format valid | Parseable JSON with required keys |
| CLI4 | Missing arg detection | stderr contains "required" |
| CLI5 | Value validation | stderr contains "positive" |
| CLI6 | Help accessible | stdout contains usage examples |

---

## Performance Test Cases

### What Are Performance Tests?

Performance tests use Locust to simulate multiple concurrent users, measuring how the backend handles load. These tests validate:

- ✅ System stability under concurrent requests
- ✅ Response time consistency
- ✅ Throughput capacity (requests per second)
- ✅ Error handling under stress

**Technology**: Locust (Python load testing framework)  
**Test File**: `backend/locustfile.py`

---

### Running Performance Tests

**Interactive Mode (with Web UI):**
```bash
cd backend
locust
# Open http://localhost:8089
# Configure: 10 users, spawn rate 1, host http://127.0.0.1:8001
```

**Headless Mode (automated):**
```bash
cd backend
locust --host=http://127.0.0.1:8001 --headless --users 10 --spawn-rate 1 --run-time 2m
```

---

### Test Case Specifications

| ID | Description | Steps | Expected Result | Notes |
|----|-------------|-------|-----------------|-------|
| **PERF1** | Moderate load (10 users) | 1. Run Locust with 10 users, spawn rate 1<br>2. Monitor for 2 minutes | All requests succeed, median <100ms, stable RPS | **Purpose**: Confirms backend handles typical concurrent load<br>**Expected RPS**: 5-10 requests/sec |
| **PERF2** | Heavy load (100 users) | 1. Run Locust with 100 users, spawn rate 5<br>2. Monitor for 5 minutes | No crashes, 95th percentile <1000ms, failure rate <1% | **Purpose**: Tests backend stability under stress<br>**Note**: May see resource contention on laptop |
| **PERF3** | Error handling under load | 1. Start Locust with 10 users<br>2. Stop backend during test<br>3. Observe error reporting | Errors reported correctly, no unhandled exceptions | **Purpose**: Ensures graceful degradation<br>**Expected**: Connection errors logged |

---

### Understanding Locust Network Output

When Locust runs, you'll see backend logs like:
```
127.0.0.1:50123 - "POST /predict HTTP/1.1" 200 OK
127.0.0.1:50124 - "POST /predict HTTP/1.1" 200 OK
127.0.0.1:50125 - "POST /predict HTTP/1.1" 200 OK
```

#### What is 127.0.0.1?

| Term | Meaning |
|------|---------|
| **127.0.0.1** | Localhost loopback address - "this computer" |
| **Purpose** | Testing without network traffic leaving the machine |
| **Aliases** | localhost, 127.0.0.1 |
| **Security** | All traffic stays local, safe for development |

#### Why Do Port Numbers Increase?

Notice: `50123, 50124, 50125...`

- **Ephemeral Ports**: OS assigns temporary ports (49152-65535) for each outgoing connection
- **One per Request**: Each HTTP request gets a new ephemeral port
- **Connection Format**: `127.0.0.1:50123 → 127.0.0.1:8001`
  - **Source**: Locust client on ephemeral port 50123
  - **Destination**: Backend server on fixed port 8001

This is normal behavior showing Locust making many individual requests.

---

### Controlling Locust Runtime

**Stopping Locust:**
- **Web UI**: Click "Stop" button at http://localhost:8089
- **Terminal**: Press `Ctrl+C`

**Automatic Stop After Duration:**
```bash
# Run for 2 minutes then auto-stop
locust --host=http://127.0.0.1:8001 --headless --users 10 --spawn-rate 1 --run-time 2m

# Run for 30 seconds
locust --host=http://127.0.0.1:8001 --headless --users 10 --spawn-rate 1 --run-time 30s

# Run for 1 hour
locust --host=http://127.0.0.1:8001 --headless --users 10 --spawn-rate 1 --run-time 1h
```

---

### Reading Locust Results

Access the Locust UI at http://localhost:8089 after starting a test.

#### Main Statistics Tab

| Metric | Meaning | Good Values | Problem Indicators |
|--------|---------|-------------|-------------------|
| **Type** | Endpoint tested | `POST /predict` | Multiple endpoints if API grows |
| **# Requests** | Total requests made | Higher = more statistical confidence | Too few requests = unreliable results |
| **# Fails** | Failed requests | 0 (or <1% for production) | Any failures need investigation |
| **Median (ms)** | 50th percentile response time | <100ms for simple APIs | >500ms indicates slowness |
| **95th %ile (ms)** | 95% complete within this time | <200ms (more important than median) | >1000ms shows inconsistent performance |
| **99th %ile (ms)** | 99% complete within this time | <500ms | >>95th percentile suggests outliers |
| **Average (ms)** | Mean response time | Close to median | Much higher than median = outliers skewing |
| **Min/Max (ms)** | Fastest/slowest requests | Min ~10ms, Max <1000ms | Max >>average suggests bottlenecks |
| **RPS** | Requests per second (throughput) | Higher = better capacity | Dropping RPS = system struggling |

---

#### Charts Tab

**Total Requests per Second:**
- ✅ Flat line = Stable performance, handling load well
- ❌ Dropping line = System struggling, hitting capacity limits

**Response Times:**
- ✅ Stable/flat = Consistent performance under load
- ❌ Increasing = Performance degrading, resource exhaustion

**Number of Users:**
- Shows user ramp-up pattern
- Helps correlate performance changes with load increases

---

### What to Look For

#### ✅ Good Performance Indicators:
- 0% failure rate
- Median <100ms
- 95th percentile <200ms
- Stable RPS throughout test
- Flat response time lines on charts

#### ❌ Problem Indicators:
- Any failures (check backend logs for errors)
- Response times increasing over time (resource exhaustion)
- RPS dropping (can't keep up with demand)
- 95th/99th percentile >> median (inconsistent, unpredictable performance)

---

### Expected Results for Iris App

With 10 concurrent users on a laptop:

| Metric | Expected Value | Reasoning |
|--------|----------------|-----------|
| **RPS** | 5-10 req/sec | Simple ML model, local development |
| **Median** | 10-50ms | Cached model, simple prediction |
| **95th %ile** | <100ms | Should be consistent |
| **Failures** | 0 | No errors expected with valid requests |

**Note**: If results are worse, it's likely due to:
- Running backend + frontend + Locust on same laptop (resource competition)
- Other applications consuming CPU/memory
- First few requests slower (model loading warmup)

---

### Key Takeaway

When running Locust with 10 users:

- ✅ All 10 "users" simulated on the computer (127.0.0.1)
- ✅ Each request gets a unique ephemeral port
- ✅ Backend stays on port 8001
- ✅ Increasing port numbers = active load testing

---

## Test Summary

| Test Layer | Purpose | Technology | Test Count | What It Validates |
|------------|---------|------------|------------|-------------------|
| **API** | Backend validation | pytest | 4 tests | Endpoint behavior, input validation, error codes |
| **Frontend** | User interface | Playwright | 6 tests | UI integration, form validation, error handling |
| **CLI** | Command-line tool | pytest + subprocess | 6 tests | CLI args, output formats, help text |
| **Performance** | Load & stress | Locust | 3 scenarios | Throughput, latency, stability under load |

**Total Test Coverage**: **19 test cases** across **4 testing layers**

---

## Notes

- All test cases assume backend running on `http://127.0.0.1:8001`
- Frontend runs on `http://localhost:3000`
- Iris model predicts: **setosa**, **versicolor**, or **virginica**
- See `TEST_PLAN.md` for overall testing strategy
- See test files for detailed implementation and inline documentation

---

**Author**: Carolina Steadham  
**Date**: January 2026  
**Project**: Conda QA Framework Demo