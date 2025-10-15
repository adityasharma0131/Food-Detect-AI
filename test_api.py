"""
API Test Script for Food Detection
==================================

This script tests the FastAPI endpoints to ensure they work correctly.
It validates:
1️⃣ The root endpoint for API metadata.
2️⃣ The /food-detection-file endpoint for image upload & prediction.
"""

import requests
import json
from pathlib import Path


def test_api_endpoint(api_url: str = "http://localhost:8000"):
    """Test the food detection API endpoint (file upload)."""
    test_image = "Media/sample_food.jpg"  # Update with your test image path

    if not Path(test_image).exists():
        print(f"❌ Error: Test image not found at {test_image}")
        return

    try:
        print(f"\n📤 Sending image file to {api_url}/food-detection-file ...")
        with open(test_image, "rb") as img_file:
            files = {"file": (Path(test_image).name, img_file, "image/jpeg")}
            response = requests.post(f"{api_url}/food-detection-file", files=files)

        if response.status_code == 200:
            result = response.json()
            print("✅ File upload API request successful!")
            print("\n🧾 Response:")
            print(json.dumps(result, indent=2))
        else:
            print(f"❌ File upload API request failed with status {response.status_code}")
            print(f"Response: {response.text}")

    except Exception as e:
        print(f"⚠️ Error (file upload endpoint): {str(e)}")


def test_root_endpoint(api_url: str = "http://localhost:8000"):
    """Test the root endpoint."""
    try:
        print(f"\n🌐 Testing root endpoint at {api_url}/ ...")
        response = requests.get(f"{api_url}/")

        if response.status_code == 200:
            print("✅ Root endpoint working!")
            print(json.dumps(response.json(), indent=2))
        else:
            print(f"❌ Root endpoint failed with status {response.status_code}")
            print(f"Response: {response.text}")

    except Exception as e:
        print(f"⚠️ Error testing root endpoint: {str(e)}")


if __name__ == "__main__":
    print("🍔 Food Detection API Test")
    print("=" * 40)

    api_url = "http://localhost:8000"

    print("\n1️⃣ Testing root endpoint...")
    test_root_endpoint(api_url)

    print("\n2️⃣ Testing food detection endpoint...")
    test_api_endpoint(api_url)
