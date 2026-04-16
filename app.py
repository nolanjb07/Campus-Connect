from flask import Flask, render_template
from routes.auth_routes import auth_bp
from routes.api_routes import api_bp
from routes.event_routes import event_bp
from utils.event_scraper import CampusEventScraper
from utils.api_client import APIClient

client = APIClient("your_api_key")
app = Flask(__name__)
app.template_folder = "templates"
app.static_folder = "static"



# Define what they user should see when they visit the root URL
@app.route("/")
def index():
    return render_template("index.html")

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(api_bp)
app.register_blueprint(event_bp)

from utils.event_scraper import CampusEventScraper

def load_scraped_events():
    scraper = CampusEventScraper("https://www.adrian.edu/calendar")
    events = scraper.scrape()

    # save to DB
    scraper.save_to_db(events)

    

if __name__ == "__main__":
    load_scraped_events()
    app.run(debug=True)




