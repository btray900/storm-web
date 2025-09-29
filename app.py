#!/usr/bin/env python3

from flask import Flask, render_template, send_from_directory
import logging

app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Path to the InkyPi weather image
WEATHER_IMAGE_PATH = "/home/admin/repos/InkyPi/src/static/images/plugins/"
WEATHER_IMAGE_FILE = "weather_PiWeather.png"


@app.route("/")
def home():
    """Home page with dashboard links and weather image"""
    return render_template("index.html")


@app.route("/weather_image")
def weather_image():
    """Serve the weather image"""
    try:
        return send_from_directory(WEATHER_IMAGE_PATH, WEATHER_IMAGE_FILE)
    except FileNotFoundError:
        logger.warning(
            f"Weather image not found: {WEATHER_IMAGE_PATH}/{WEATHER_IMAGE_FILE}"
        )
        # Return a placeholder or error image
        return send_from_directory("static", "placeholder.png")


@app.route("/health")
def health():
    """Health check endpoint"""
    return {"status": "healthy", "service": "Storm Dashboard"}


if __name__ == "__main__":
    logger.info("Starting Storm Dashboard on port 80")
    app.run(host="0.0.0.0", port=80, debug=False)
