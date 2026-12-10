
from PIL import Image, UnidentifiedImageError
import requests
from io import BytesIO

image_urls = [
    "https://upload.wikimedia.org/wikipedia/commons/e/e8/The_Joker_at_Wax_Museum_Plus.jpg",
    "https://upload.wikimedia.org/wikipedia/en/9/98/Joker_%28DC_Comics_character%29.jpg"
]

images = []

headers = {
    "User-Agent": "Mozilla/5.0"
}

for url in image_urls:
    try:
        response = requests.get(url, headers=headers, timeout=20)

        # Check HTTP errors
        response.raise_for_status()

        # Check whether the server returned an image
        content_type = response.headers.get("Content-Type", "")

        if not content_type.startswith("image/"):
            print(f"Not an image: {url}")
            print(f"Server returned: {content_type}")
            continue

        # Decode image
        image = Image.open(BytesIO(response.content)).convert("RGB")

        images.append(image)

        print(f"Successfully loaded: {url}")

    except requests.RequestException as e:
        print(f"Download error: {e}")

    except (UnidentifiedImageError, OSError) as e:
        print(f"Image decoding error: {e}")
