"""
image_generator.py
Simple Hugging Face Inference API client for InteriorGenAI.
"""

import os
from io import BytesIO

import requests
from PIL import Image
from dotenv import load_dotenv

load_dotenv()

API_TOKEN = os.getenv("HUGGINGFACE_API_TOKEN", "")
MODEL_ID = os.getenv(
    "IMAGE_MODEL",
    "stabilityai/stable-diffusion-xl-base-1.0",
)

API_URL = f"https://api-inference.huggingface.co/models/{MODEL_ID}"


def generate_image(prompt: str) -> Image.Image:
    """Generate an image from a text prompt."""
    if not API_TOKEN:
        raise ValueError("HUGGINGFACE_API_TOKEN is missing.")

    headers = {
        "Authorization": f"Bearer {API_TOKEN}",
        "Content-Type": "application/json",
    }

    payload = {
        "inputs": prompt,
        "options": {"wait_for_model": True},
    }

    response = requests.post(API_URL, headers=headers, json=payload, timeout=300)

    if response.status_code != 200:
        raise RuntimeError(
            f"Image generation failed ({response.status_code}): {response.text}"
        )

    return Image.open(BytesIO(response.content))


def save_image(image: Image.Image, output_path: str) -> None:
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    image.save(output_path)


if __name__ == "__main__":
    demo_prompt = (
        "Ultra realistic cozy Scandinavian living room, oak wood floor, "
        "warm lighting, indoor plants, magazine-quality interior photography."
    )

    img = generate_image(demo_prompt)
    save_image(img, "outputs/demo.png")
    print("Saved: outputs/demo.png")
