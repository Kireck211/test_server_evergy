# Energy Data API Server

A simple Python Flask server with an endpoint to receive energy data.

## Installation

1. Create a virtual environment (recommended):

```bash
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Server

Start the server with:

```bash
python app.py
```

The server will run on `http://localhost:5000`

## API Endpoints

### GET /

Hello World endpoint to check if the server is running.

**Response:**

```json
{
  "message": "Hello World! Energy Data API is running."
}
```

### POST /energy-data

Endpoint to receive energy data.

**Request Body:**

```json
{
  "source": "string",
  "panels": 10,
  "battery_temp": 25,
  "solar_generation": 5000,
  "backup_time": 120,
  "battery_percentage": 85,
  "availability": {
    "battery": true,
    "panels": true,
    "network": true
  }
}
```

**Success Response (200):**

```json
{
  "message": "Energy data received successfully",
  "data": { ... }
}
```

**Error Response (400):**

```json
{
  "error": "Missing required field: <field_name>"
}
```

## Testing

You can test the endpoint using curl:

```bash
# Test hello world endpoint
curl http://localhost:5000/

# Test energy-data endpoint
curl -X POST http://localhost:5000/energy-data \
  -H "Content-Type: application/json" \
  -d '{
    "source": "solar",
    "panels": 10,
    "battery_temp": 25,
    "solar_generation": 5000,
    "backup_time": 120,
    "battery_percentage": 85,
    "availability": {
      "battery": true,
      "panels": true,
      "network": true
    }
  }'
```
