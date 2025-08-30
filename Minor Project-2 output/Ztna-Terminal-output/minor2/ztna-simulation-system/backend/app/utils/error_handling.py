def handle_error(error):
    response = {
        "success": False,
        "message": str(error)
    }
    return response, 400

def not_found_error(error):
    response = {
        "success": False,
        "message": "Resource not found"
    }
    return response, 404

def internal_server_error(error):
    response = {
        "success": False,
        "message": "An internal server error occurred"
    }
    return response, 500