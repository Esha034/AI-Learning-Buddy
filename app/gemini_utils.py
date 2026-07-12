"""
Utility functions for connecting to Google Gemini
Uses the new google-genai SDK (stable v1 API endpoint).
"""

import os
from google import genai
from google.genai import types
from config import MODEL_NAME


def get_api_key(api_key=None):
    """
    Resolve the API key from the provided argument or environment variable.
    """
    if not api_key:
        api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "Gemini API Key not found. Please configure it in the sidebar "
            "or set the GEMINI_API_KEY environment variable."
        )
    return api_key


def generate_response(prompt, api_key=None):
    """
    Generate a response from Gemini.
    """

    resolved_key = get_api_key(api_key)

    client = genai.Client(api_key=resolved_key)

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    if hasattr(response, "text") and response.text:
        return response.text

    return str(response)