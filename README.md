# 🍔 Food Detection & Nutrient Analysis System

[![FastAPI](https://img.shields.io/badge/FastAPI-0.116.1-009688.svg?style=flat&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-FF4B4B.svg?style=flat&logo=streamlit)](https://streamlit.io/)
[![Python](https://img.shields.io/badge/Python-3.8+-3776ab.svg?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Groq](https://img.shields.io/badge/Groq-AI%20Powered-orange.svg?style=flat)](https://groq.com/)
[![License](https://img.shields.io/badge/License-MIT-blue.svg?style=flat)](LICENSE)

An enterprise-grade **AI-powered food recognition and nutrient analysis system** featuring a dual-interface architecture: a **FastAPI backend service** and an **interactive Streamlit web application**.  
Built with Meta’s Llama Vision models via **Groq API**, this system provides accurate food identification, portion estimation, and detailed nutritional insights for health, diet, and food analytics applications.

---

## 🍽️ System Demo

![Food Detection Demo](https://github.com/example/food-detection/blob/main/Media/video.gif)

*Experience the power of AI-driven food recognition and nutrition insights in action.*

---

## 🎯 Key Features

### 🍕 Core Capabilities
- **🍱 Food Item Recognition**: Detects and classifies 1000+ food items (meals, snacks, beverages, fruits, vegetables, etc.)
- **📊 Nutritional Analysis**: Estimates calories, macronutrients (protein, fat, carbohydrates), and micronutrients (vitamins, minerals)
- **⚖️ Portion Estimation**: Automatically estimates portion sizes and weight based on visual context
- **🧠 AI Confidence Scoring**: Provides confidence percentages (0–100%) for each detected food item
- **💡 Diet Insights**: Suggests healthier alternatives or complementary meal ideas
- **⚡ Real-Time Processing**: Optimized inference pipeline with sub-5-second response times

---

## 🏗️ Architecture Components
- **FastAPI Backend (`app.py`)**: RESTful API service for image uploads and AI inference
- **Streamlit Frontend (`main.py`)**: User-friendly web interface for interactive food detection
- **Core AI Engine (`FoodDetection/main.py`)**: Vision-based food recognition and nutrient estimation engine powered by Meta Llama Vision
- **Utility Layer (`utils.py`)**: Image preprocessing, base64 encoding, and data transformation utilities
- **Cloud Deployment**: Scalable, production-ready configuration for platforms like Vercel or Railway

---

## 📂 Project Architecture

### Directory Structure

**Main Application Components**
- **🚀 main.py** — Streamlit web app: image upload, preview, results visualization
- **🔧 app.py** — FastAPI backend: handles uploads, inference requests, and responses
- **🧠 FoodDetection/main.py** — Core AI engine with Groq API integration
- **🛠️ utils.py** — Image processing and encoding utilities
- **📋 requirements.txt** — Dependency management
- **📁 Media/** — Sample test images and videos

---

## 🍔 Core Module: `FoodDetection/main.py`

The heart of the system, featuring the **`FoodDetector` Class**, which provides AI-powered **food item recognition** and **nutritional analysis** using Groq’s Llama Vision models.

### 🧩 `FoodAnalysisResult` DataClass
Structured result format:
- `food_items`: List of detected food items  
- `estimated_calories`: Approximate total calorie count  
- `macronutrients`: Breakdown of protein, fat, and carbs  
- `micronutrients`: Key vitamins and minerals (when available)  
- `confidence_scores`: AI confidence levels  
- `portion_estimation`: Size/weight estimation per item  
- `health_recommendations`: Dietary advice or alternatives  
- `analysis_timestamp`: ISO 8601 timestamp  

---

## 🚀 Quick Start Guide

### Prerequisites
- **Python 3.8+**
- **Groq API Key** ([Get one here](https://console.groq.com/))
- **Git** for repository cloning

### 1️⃣ Setup
```bash
git clone https://github.com/your-username/food-detection.git
cd food-detection/Front
python -m venv venv
source venv/bin/activate  # or .\venv\Scripts\Activate.ps1 (Windows)
"# Food-Detect-AI" 
