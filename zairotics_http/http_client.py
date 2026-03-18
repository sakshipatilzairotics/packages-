import requests

# GET Request Helper
def get_request(url, timeout=10):
    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()
        return {
            "status": "success",
            "data": response.json()
        }
    except requests.exceptions.Timeout:
        return {
            "status": "error",
            "message": "Request timed out"
        }
    except requests.exceptions.RequestException as e:
        return {
            "status": "error",
            "message": str(e)
        }


# POST Request Helper
def post_request(url, data=None, timeout=10):
    try:
        response = requests.post(url, json=data, timeout=timeout)
        response.raise_for_status()
        return {
            "status": "success",
            "data": response.json()
        }
    except requests.exceptions.Timeout:
        return {
            "status": "error",
            "message": "Request timed out"
        }
    except requests.exceptions.RequestException as e:
        return {
            "status": "error",
            "message": str(e)
        }