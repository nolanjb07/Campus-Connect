import re
from bs4 import BeautifulSoup
import sqlite3
import requests



class CampusEventScraper():
    """
    A class to scrape events from Adrian College events site
    Attributes:
    -----------
    url: str
        The URL of the events page to scrape
    
    Methods:
    -----------
    __init__(self, url):
        Initializes the scraper with the given URL.
    fetch_page(self):
        Fetches the HTML content of the events page.
    parse_events(self, html):
        Parses the HTML to extract event information and returns a list of events.
    scrape(self):
        Main method to perform the scraping process and return the list of events.
    save_to_db(self, events):
        Saves the scraped events to the database.
    """
    # Initilazing the class for the scraper with the URL
    def __init__(self, url):

        """Initializes the scraper with the given URL.
        Parameters:
        -----------
        url: str
            The URL of the events page to scrape.
        """
        self.url = url

    # Getting the page content for use
    def fetch_page(self):
        """Fetches the HTML content of the events page.
        Returns:
        -----------
        str
            The HTML content of the events page, or None if the request fails.
        """
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(self.url, headers=headers)
        # Check for successful response
        if response.status_code != 200:
            print("Failed to fetch page:", response.status_code)
            return None

        return response.text

    # Parsing the site to get the event info and returning it as a list of dicts
    def parse_events(self, html):
        """Parses the HTML to extract event information.
        Parameters:
        -----------
        html: str
            The HTML content of the events page.
        Returns:
        -----------
        list of dict
            A list of dictionaries, each containing information about an event.
        """
        soup = BeautifulSoup(html, "html.parser")
        event_elements = soup.find_all("a", class_="event")
        events = []
        # checking the elements for the event info and handling any errors that may come up
        for element in event_elements:
            try:
                title_tag = element.find("p", class_="title")
                date_tag = element.find("p", class_="date")

                title = title_tag.get_text(strip=True) if title_tag else "No title"
                date_text = date_tag.get_text(strip=True) if date_tag else "No date"

                raw_date = element.get("data-date", "")
                link = "https://www.adrian.edu" + element.get("href", "")

                events.append({
                    "title": title,
                    "date": date_text,
                    "raw_date": raw_date,
                    "location": "Adrian College",
                    "link": link
                })
            # More error handling
            except Exception as e:
                print("Error parsing event:", e)

        return events
    # Main function to scrape the events
    def scrape(self):
        """Main method to perform the scraping process.
        Returns:
        -----------
        list of dict
            A list of dictionaries, each containing information about an event.
        """
        html = self.fetch_page()
        if not html:
            return []

        return self.parse_events(html)
    # Saving the events to the database for use in the app
    def save_to_db(self, events):
        """Saves the scraped events to the database.
        Parameters:
        -----------
        events: list of dict
            A list of dictionaries, each containing information about an event.
        """
        conn = sqlite3.connect("db/campusconnect.db")
        cursor = conn.cursor()

        # Clear existing data first
        cursor.execute("DELETE FROM external_events")

        # Insert new scraped events
        for event in events:
            cursor.execute("""
                INSERT INTO external_events (title, location, date, description)
                VALUES (?, ?, ?, ?)
            """, (
                event["title"],
                event["location"],
                event["date"],
                event.get("description", "No description available")
            ))

        conn.commit()
        conn.close()