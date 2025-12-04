#!/usr/bin/env python3
"""Post image to Facebook Page using Graph API."""

import os
from pathlib import Path
import requests
from dotenv import load_dotenv


def load_config():
    """Load configuration from environment variables."""
    load_dotenv()

    page_id = os.getenv('FACEBOOK_PAGE_ID')
    page_token = os.getenv('FACEBOOK_PAGE_ACCESS_TOKEN')

    if not all([page_id, page_token]):
        raise ValueError(
            "Missing credentials. Please set FACEBOOK_PAGE_ID and "
            "FACEBOOK_PAGE_ACCESS_TOKEN in .env file"
        )

    return page_id, page_token


def post_photo(page_id, access_token, image_path, message=""):
    """
    Post a photo to Facebook Page.

    Args:
        page_id: Facebook Page ID
        access_token: Page access token
        image_path: Path to image file
        message: Optional caption for the photo

    Returns:
        Response from Facebook API
    """
    url = f"https://graph.facebook.com/v22.0/{page_id}/photos"

    image_file = Path(image_path)
    if not image_file.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    with open(image_file, 'rb') as img:
        files = {'source': img}
        data = {
            'access_token': access_token,
            'message': message
        }

        response = requests.post(url, files=files, data=data)

    return response


def main():
    """Main execution function."""
    try:
        page_id, page_token = load_config()

        image_path = 'hello_world.jpg'
        message = 'Hello World! 🌍'

        print(f"Posting {image_path} to Facebook Page...")

        response = post_photo(page_id, page_token, image_path, message)

        if response.status_code == 200:
            result = response.json()
            post_id = result.get('post_id', result.get('id'))
            print(f"✓ Photo posted successfully!")
            print(f"  Post ID: {post_id}")
        else:
            print(f"✗ Error posting photo:")
            print(f"  Status: {response.status_code}")
            print(f"  Response: {response.text}")

    except Exception as e:
        print(f"✗ Error: {e}")
        return 1

    return 0


if __name__ == '__main__':
    exit(main())
