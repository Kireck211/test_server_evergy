from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/energy-data', methods=['POST'])
def energy_data():
    """
    POST endpoint to receive energy data
    Expected JSON body:
    {
        "source": string,
        "panels": integer,
        "battery_temp": integer,
        "solar_generation": integer,
        "backup_time": integer,
        "battery_percentage": integer,
        "availability": {
            "battery": bool,
            "panels": bool,
            "network": bool
        }
    }
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['source', 'panels', 'battery_temp', 'solar_generation', 
                          'backup_time', 'battery_percentage', 'availability']
        
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Validate availability object
        if not isinstance(data['availability'], dict):
            return jsonify({'error': 'availability must be an object'}), 400
        
        availability_fields = ['battery', 'panels', 'network']
        for field in availability_fields:
            if field not in data['availability']:
                return jsonify({'error': f'Missing required field in availability: {field}'}), 400
        
        # Process the data (for now, just echo it back with a success message)
        response = {
            'message': 'Energy data received successfully',
            'data': data
        }
        
        return jsonify(response), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/', methods=['GET'])
def hello_world():
    """Simple hello world endpoint"""
    return jsonify({'message': 'Hello World! Energy Data API is running.'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

