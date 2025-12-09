# Rule-Based Task Automation Engine

Simple Flask API for applying rule-based transformations to task data using Pandas.

## Features

- **Rule-based transformations**: Automatically apply business rules to task data
- **Statistical analysis**: Get summary statistics for numeric columns
- **RESTful API**: Clean endpoints for data processing and analysis
- **Test coverage**: Comprehensive pytest tests for the rule engine

## Project Structure

```
project/
├── app.py                 # Flask application with API endpoints
├── data/
│   └── tasks.csv         # Sample task data
├── rules/
│   └── engine.py         # Rule engine implementation
├── tests/
│   └── test_rules.py     # Pytest test suite
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Installation

1. Install dependencies:
```bash
pip install flask pandas pytest
```

Or use the requirements file:
```bash
pip install -r requirements.txt
```

## Usage

### Running the API Server

Start the Flask development server:
```bash
python app.py
```

The API will be available at `http://localhost:5000`

### API Endpoints

#### 1. Apply Rules
Apply rule-based transformations to task data:
```bash
GET http://localhost:5000/apply-rules
```

Returns the processed dataset with rules applied.

#### 2. Get Statistics
Get Pandas summary statistics for numeric columns:
```bash
GET http://localhost:5000/stats
```

Returns statistical summaries including mean, std, min, max, etc.

#### 3. List Rules
Get a list of all available rules:
```bash
GET http://localhost:5000/rules
```

Returns the list of rules defined in the engine.

#### 4. API Information
Get API information:
```bash
GET http://localhost:5000/
```

## Rules

The engine applies the following rules:

1. **Priority Rule**: If amount > 1000, set priority to "HIGH", otherwise "NORMAL"
2. **Assignment Rule**: If category == "support", assign task to "agent_1"
3. **Status Escalation Rule**: If amount > 3000 and status == "pending", set status to "urgent"

## Testing

Run the test suite:
```bash
pytest tests/
```

Or with verbose output:
```bash
pytest tests/ -v
```

## Example Usage

### Using curl:

```bash
# Apply rules
curl http://localhost:5000/apply-rules

# Get statistics
curl http://localhost:5000/stats

# List rules
curl http://localhost:5000/rules
```

### Using Python requests:

```python
import requests

# Apply rules
response = requests.get('http://localhost:5000/apply-rules')
data = response.json()
print(data)

# Get statistics
response = requests.get('http://localhost:5000/stats')
stats = response.json()
print(stats)
```

## Notes

This is an internal tool. Feel free to add more rules as needed.

