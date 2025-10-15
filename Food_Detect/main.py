"""
AI-Powered Food Detection & Nutritional Analysis System
=======================================================

This module analyzes uploaded food images using the Groq Vision API
to identify dishes (e.g., 🍔 Burger, 🍕 Pizza, 🥗 Salad) and provide
detailed nutritional facts, ingredients, and health insights.

Author: Hyperlink Health AI Labs
Version: 2.0
"""

import os
import json
import logging
import sys
from typing import Dict, Optional, List
from dataclasses import dataclass
from datetime import datetime
from groq import Groq
from dotenv import load_dotenv

# ------------------------------------------------------
# 🧩 Logging Configuration
# ------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)
logger = logging.getLogger("🍔 FoodDetector")

# ------------------------------------------------------
# 🍱 Dataclass for Food Analysis Result
# ------------------------------------------------------
@dataclass
class FoodAnalysisResult:
    """Dataclass for structured food detection output."""
    food_detected: bool
    food_name: Optional[str]
    food_type: str
    calories: str
    confidence: float
    ingredients: List[str]
    nutritional_info: List[str]
    health_insights: List[str]
    dietary_warnings: List[str]
    analysis_timestamp: str = datetime.now().astimezone().isoformat()


# ------------------------------------------------------
# 🤖 Food Detector Class
# ------------------------------------------------------
class FoodDetector:
    """
    AI-powered Food Detection & Nutritional Analysis System.

    Features:
      - Detects food type (e.g., burger, pizza, salad)
      - Estimates calories and key nutrients
      - Lists major ingredients
      - Provides health benefits & dietary cautions
    """

    PRIMARY_MODEL = "meta-llama/llama-4-scout-17b-16e-instruct"
    FALLBACK_MODEL = "llama-3.3-70b-versatile"

    DEFAULT_TEMPERATURE = 0.3
    DEFAULT_MAX_TOKENS = 1400

    def __init__(self, api_key: Optional[str] = None):
        """Initialize Groq client and load API key."""
        load_dotenv()
        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("❌ GROQ_API_KEY not found in environment variables")

        self.client = Groq(api_key=self.api_key)
        logger.info("✅ Food Detector initialized successfully with Groq API")

    # --------------------------------------------------
    # 🧠 Prompt Template
    # --------------------------------------------------
    def create_analysis_prompt(self) -> str:
        """Generate consistent analysis prompt for AI model."""
        return (
            "You are a world-class AI Nutrition Analyst specializing in visual food recognition.\n"
            "Analyze the uploaded image and return detailed, structured JSON data.\n\n"
            "If the image does NOT contain food, return:\n"
            "{\n"
            '  "food_detected": false,\n'
            '  "food_name": null,\n'
            '  "food_type": "invalid_image",\n'
            '  "calories": "N/A",\n'
            '  "confidence": 98,\n'
            '  "ingredients": ["This image does not contain food."],\n'
            '  "nutritional_info": [],\n'
            '  "health_insights": [],\n'
            '  "dietary_warnings": ["Please upload a clear food image for analysis."]\n'
            "}\n\n"
            "If the image DOES contain food, respond with structured JSON like this:\n"
            "{\n"
            '  "food_detected": true,\n'
            '  "food_name": "Cheeseburger",\n'
            '  "food_type": "Fast Food / Sandwich",\n'
            '  "calories": "320 kcal per serving",\n'
            '  "confidence": 94.5,\n'
            '  "ingredients": ["Beef patty", "Cheddar cheese", "Lettuce", "Tomato", "Bun", "Mayonnaise"],\n'
            '  "nutritional_info": [\n'
            '    "Protein: 18g", "Carbohydrates: 30g", "Fat: 15g",\n'
            '    "Sodium: 520mg", "Cholesterol: 55mg", "Fiber: 2g"\n'
            "  ],\n"
            '  "health_insights": [\n'
            '    "High in protein and iron.", "Contains saturated fats.", "Best enjoyed in moderation."\n'
            "  ],\n"
            '  "dietary_warnings": [\n'
            '    "Not suitable for low-sodium diets.", "Limit intake for heart health."\n'
            "  ]\n"
            "}\n"
        )

    # --------------------------------------------------
    # 🍳 Image Analysis via Base64
    # --------------------------------------------------
    def analyze_food_image_base64(
        self, base64_image: str, temperature: float = None, max_tokens: int = None
    ) -> Dict:
        """Analyze base64-encoded image and return structured food data."""
        try:
            logger.info("📸 Starting food image analysis with Groq Vision...")

            if not isinstance(base64_image, str):
                raise ValueError("base64_image must be a string")
            if not base64_image.strip():
                raise ValueError("base64_image cannot be empty")

            # Clean prefix if present
            if base64_image.startswith("data:"):
                base64_image = base64_image.split(",", 1)[1]

            # Parameters
            temperature = temperature or self.DEFAULT_TEMPERATURE
            max_tokens = max_tokens or self.DEFAULT_MAX_TOKENS

            # Attempt with primary model first
            try:
                logger.info(f"🧠 Using primary model: {self.PRIMARY_MODEL}")
                completion = self.client.chat.completions.create(
                    model=self.PRIMARY_MODEL,
                    messages=[
                        {
                            "role": "user",
                            "content": [
                                {"type": "text", "text": self.create_analysis_prompt()},
                                {
                                    "type": "image_url",
                                    "image_url": {
                                        "url": f"data:image/jpeg;base64,{base64_image}"
                                    },
                                },
                            ],
                        }
                    ],
                    temperature=temperature,
                    max_completion_tokens=max_tokens,
                    top_p=1,
                    stream=False,
                )
            except Exception as e:
                logger.warning(f"⚠️ Primary model failed: {e}. Trying fallback model...")
                completion = self.client.chat.completions.create(
                    model=self.FALLBACK_MODEL,
                    messages=[
                        {
                            "role": "user",
                            "content": [
                                {"type": "text", "text": self.create_analysis_prompt()},
                                {
                                    "type": "image_url",
                                    "image_url": {
                                        "url": f"data:image/jpeg;base64,{base64_image}"
                                    },
                                },
                            ],
                        }
                    ],
                    temperature=temperature,
                    max_completion_tokens=max_tokens,
                    top_p=1,
                    stream=False,
                )

            logger.info("✅ API response received successfully.")
            content = completion.choices[0].message.content
            return self._parse_response(content)

        except Exception as e:
            logger.error(f"❌ Food analysis failed: {str(e)}")
            raise RuntimeError(f"Food analysis error: {str(e)}")

    # --------------------------------------------------
    # 🧩 Response Parser
    # --------------------------------------------------
    def _parse_response(self, response_content: str) -> Dict:
        """Safely parse API JSON response from model output."""
        try:
            # Clean markdown formatting if present
            cleaned = response_content.strip()
            if cleaned.startswith("```json"):
                cleaned = cleaned.replace("```json", "").replace("```", "").strip()
            elif cleaned.startswith("```"):
                cleaned = cleaned.replace("```", "").strip()

            data = json.loads(cleaned)
            logger.info("📦 JSON parsed successfully.")

            return FoodAnalysisResult(
                food_detected=bool(data.get("food_detected", False)),
                food_name=data.get("food_name"),
                food_type=data.get("food_type", "unknown"),
                calories=data.get("calories", "N/A"),
                confidence=float(data.get("confidence", 0)),
                ingredients=data.get("ingredients", []),
                nutritional_info=data.get("nutritional_info", []),
                health_insights=data.get("health_insights", []),
                dietary_warnings=data.get("dietary_warnings", []),
            ).__dict__

        except json.JSONDecodeError:
            import re

            json_match = re.search(r"\{.*\}", response_content, re.DOTALL)
            if json_match:
                try:
                    data = json.loads(json_match.group())
                    return FoodAnalysisResult(
                        food_detected=bool(data.get("food_detected", False)),
                        food_name=data.get("food_name"),
                        food_type=data.get("food_type", "unknown"),
                        calories=data.get("calories", "N/A"),
                        confidence=float(data.get("confidence", 0)),
                        ingredients=data.get("ingredients", []),
                        nutritional_info=data.get("nutritional_info", []),
                        health_insights=data.get("health_insights", []),
                        dietary_warnings=data.get("dietary_warnings", []),
                    ).__dict__
                except json.JSONDecodeError:
                    pass

            logger.error("❌ Could not parse JSON response.")
            raise ValueError(f"Invalid response from model: {response_content[:200]}...")


# ------------------------------------------------------
# 🧪 Local Test Entrypoint
# ------------------------------------------------------
def main():
    """Run standalone test to ensure FoodDetector loads correctly."""
    try:
        detector = FoodDetector()
        print("\n✅ Food Detector ready to analyze images!")
        print("Use detector.analyze_food_image_base64(base64_image) to test.\n")
    except Exception as e:
        logger.critical(f"Startup failure: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
