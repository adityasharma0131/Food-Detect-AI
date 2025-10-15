from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.responses import JSONResponse
import logging
from utils import convert_image_to_base64_and_test, test_with_base64_data

# ----------------------------------------------------
# ⚙️ Logging Configuration
# ----------------------------------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ----------------------------------------------------
# 🍔 FastAPI Application Setup
# ----------------------------------------------------
app = FastAPI(title="Food Detection API", version="1.0.0")


# ----------------------------------------------------
# 🧠 Endpoint: Food Detection via Image Upload
# ----------------------------------------------------
@app.post("/food-detection-file")
async def food_detection_file(file: UploadFile = File(...)):
    """
    Detects food type and nutritional information from an uploaded image.
    Accepts multipart/form-data with an image file.
    """
    try:
        logger.info(f"📸 Received image for food detection: {file.filename}")

        # Read the file into memory
        contents = await file.read()

        # Convert to base64 and process with ML model
        result = convert_image_to_base64_and_test(contents)

        if result is None:
            raise HTTPException(status_code=500, detail="Failed to process food image")

        logger.info("✅ Food detection completed successfully")
        return JSONResponse(content=result)

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Error in food detection: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


# ----------------------------------------------------
# 🏠 Root Endpoint (Info)
# ----------------------------------------------------
@app.get("/")
async def root():
    """Root endpoint providing API information"""
    return {
        "message": "🍔 Food Detection API",
        "version": "1.0.0",
        "endpoints": {
            "food_detection_file": "/food-detection-file (POST, file upload)"
        }
    }
