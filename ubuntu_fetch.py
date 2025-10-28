import os
import requests
from urllib.parse import urlparse
from datetime import datetime

def fetch_image():
    print("🌍 In the spirit of Ubuntu — we connect, share, and learn together.")
    url = input("Please enter the image URL: ").strip()

    # Create directory if it doesn't exist
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Attempt to fetch the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raises HTTPError for bad responses

        # Try to extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename, generate one
        if not filename or '.' not in filename:
            filename = f"image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"

        # Full path to save the image
        file_path = os.path.join(save_dir, filename)

        # Save image in binary mode
        with open(file_path, "wb") as file:
            file.write(response.content)

        print(f"✅ Image fetched successfully and saved as: {file_path}")

    except requests.exceptions.MissingSchema:
        print("⚠️ The URL seems invalid. Please include 'http://' or 'https://'.")
    except requests.exceptions.HTTPError as e:
        print(f"🚫 HTTP error occurred: {e}")
    except requests.exceptions.ConnectionError:
        print("🌐 Connection failed. Check your internet and try again.")
    except requests.exceptions.Timeout:
        print("⏳ The request timed out. Try again later.")
    except Exception as e:
        print(f"😔 Something unexpected happened: {e}")

if __name__ == "__main__":
    fetch_image()
