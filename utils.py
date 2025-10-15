"""
Base64 Image Test for Food Detection
====================================

This script demonstrates how to send base64-encoded food image data
to the detector for classification and nutrition estimation.
"""

import json
import sys
import base64
from pathlib import Path

# Add the Food Detection directory to Python path (if needed)
sys.path.insert(0, str(Path(__file__).parent / "FoodDetection"))

try:
    # Import your main detector class (replace with your actual model file if different)
    from Food_Detect.main import FoodDetector

except ImportError as e:
    print(f'{{"error": "Could not import FoodDetector: {str(e)}"}}')
    sys.exit(1)


def test_with_base64_data(base64_image_string: str):
    """
    Test food detection with base64 image data.

    Args:
        base64_image_string (str): Base64 encoded image data.
    """
    try:
        detector = FoodDetector()
        result = detector.analyze_food_image_base64(base64_image_string)
        print(json.dumps(result, indent=2))
        return result
    except Exception as e:
        print(f'{{"error": "{str(e)}"}}')
        return None

def convert_image_to_base64_and_test(image_bytes: bytes):
    import base64, logging
    from Food_Detect.main import FoodDetector  # adjust path if needed
    logger = logging.getLogger(__name__)

    try:
        if not image_bytes:
            logger.error("No image bytes provided")
            return None

        base64_string = base64.b64encode(image_bytes).decode("utf-8")
        detector = FoodDetector()
        result = detector.analyze_food_image_base64(base64_string)
        return result
    except Exception as e:
        logger.error(f"❌ Error while processing image: {e}")
        return None



def main():
    """
    Example local test — converts an image to base64 and runs the model.
    """
    try:
        image_path = "Media/sample_food.jpg"  # Change to your test image path
        with open(image_path, "rb") as f:
            image_bytes = f.read()

        convert_image_to_base64_and_test(image_bytes)

    except FileNotFoundError:
        print('{"error": "Sample image not found. Please place one at Media/sample_food.jpg"}')
    except Exception as e:
        print(f'{{"error": "{str(e)}"}}')


if __name__ == "__main__":
    main()
