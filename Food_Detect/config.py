"""
Configuration module for Food Detection System
==============================================

This module provides centralized configuration management for the
Food Detection application. It handles API keys, model parameters,
logging settings, and other application-wide configurations through
environment variables and sensible defaults.

Classes:
    AppConfig: Main configuration dataclass containing all application settings

Usage:
    >>> config = AppConfig.from_env()
    >>> detector = FoodDetector(api_key=config.openai_api_key)
"""

import os
from dataclasses import dataclass
from typing import Optional


@dataclass
class AppConfig:
    """
    Application configuration settings for the Food Detection System.

    This dataclass encapsulates all configuration parameters required for
    the application to function properly. It provides a centralized way
    to manage API credentials, model settings, logging configuration, and
    supported file formats.

    The configuration can be loaded from environment variables using the
    from_env() class method, which simplifies deployment across environments.

    Attributes:
        openai_api_key (str): API key for OpenAI or similar AI services (required)
        model_name (str): Name of the AI or ML model to use for food classification
        model_temperature (float): Sampling temperature for text or reasoning models
        max_completion_tokens (int): Maximum token limit for model responses
        log_level (str): Logging verbosity level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file (str): Path to the log file for application logging
        supported_formats (tuple): Tuple of supported image file extensions

    Example:
        >>> # Create config from environment variables
        >>> config = AppConfig.from_env()
        >>> 
        >>> # Create config with custom values
        >>> config = AppConfig(
        ...     openai_api_key="your-api-key",
        ...     model_temperature=0.5,
        ...     log_level="DEBUG"
        ... )
    """

    # API Configuration
    openai_api_key: str  # Required API key for AI/ML services
    model_name: str = "mobilenet_v2"  # Default food classification model
    model_temperature: float = 0.3  # Controls randomness in text-based models
    max_completion_tokens: int = 1024  # Max tokens for AI model responses

    # Logging Configuration
    log_level: str = "INFO"
    log_file: str = "food_detection.log"

    # Analysis Configuration
    supported_formats: tuple = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff')

    @classmethod
    def from_env(cls) -> "AppConfig":
        """
        Create configuration instance from environment variables.

        Environment Variables:
            OPENAI_API_KEY (required): API key for AI services
            MODEL_NAME (optional): Override default model name
            MODEL_TEMPERATURE (optional): Override default temperature
            MAX_COMPLETION_TOKENS (optional): Override default token limit
            LOG_LEVEL (optional): Override default logging level
            LOG_FILE (optional): Override default log file path

        Returns:
            AppConfig: Configured instance with values from environment variables

        Raises:
            ValueError: If OPENAI_API_KEY is not set
        """
        openai_api_key = os.getenv("OPENAI_API_KEY")
        if not openai_api_key:
            raise ValueError("OPENAI_API_KEY environment variable is required")

        return cls(
            openai_api_key=openai_api_key,
            model_name=os.getenv("MODEL_NAME", cls.model_name),
            model_temperature=float(
                os.getenv("MODEL_TEMPERATURE", cls.model_temperature)
            ),
            max_completion_tokens=int(
                os.getenv("MAX_COMPLETION_TOKENS", cls.max_completion_tokens)
            ),
            log_level=os.getenv("LOG_LEVEL", cls.log_level),
            log_file=os.getenv("LOG_FILE", cls.log_file),
        )
