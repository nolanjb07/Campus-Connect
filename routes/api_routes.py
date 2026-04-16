from flask import Blueprint, render_template
from utils.api_client import APIClient

api_bp = Blueprint('api', __name__)
# Defining the route for the API
@api_bp.route("/api")
# This route calls the API for the data
def api():
    client = APIClient("your_api_key")
    weather = client.get_weather("Adrian, MI")

    return render_template("api.html", weather=weather)
