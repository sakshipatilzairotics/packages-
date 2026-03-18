import json

# SUCCESS RESPONSE
def success_response(message="Success", data=None):
    return {
        "status": "success",
        "message": message,
        "data": data
    }

# ERROR RESPONSE
def error_response(message="Error", data=None):
    return {
        "status": "error",
        "message": message,
        "data": data
    }

# Convert Response to JSON (Optional)
def to_json(response_dict):
    return json.dumps(response_dict, indent=4)