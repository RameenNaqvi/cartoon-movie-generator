import requests
import os
import time
from dotenv import load_dotenv

load_dotenv()

def generate_scene_image(scene: dict, character_name: str) -> str:

    emotion_styles = {
        "joy": "bright warm golden lighting, happy cheerful atmosphere, sunny",
        "sadness": "dark blue moody lighting, rain, somber atmosphere, tears",
        "fear": "dark shadows, tense dramatic lighting, stormy",
        "hope": "soft warm sunrise light, uplifting, gentle colors",
        "love": "warm golden soft light, tender gentle atmosphere",
        "triumph": "epic golden light, victorious, celebratory, bright"
    }

    prompt = (
        f"Pixar 3D animation style cartoon scene. "
        f"{scene['description']} "
        f"Main character named {character_name}. "
        f"Mood: {emotion_styles.get(scene['emotion'], 'cinematic')}. "
        f"Camera: {scene['camera']}. "
        f"High quality professional animation, expressive characters, "
        f"cinematic composition, movie quality, 16:9 aspect ratio."
    )

    print(f"  Generating image for scene {scene['scene_number']}...")

    API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-xl-base-1.0"

    headers = {
        "Authorization": f"Bearer {os.getenv('HF_API_KEY')}",
        "Content-Type": "application/json"
    }

    payload = {
        "inputs": prompt,
        "parameters": {
            "width": 1024,
            "height": 576,
            "num_inference_steps": 25,
            "guidance_scale": 7.5
        }
    }

    for attempt in range(3):
        response = requests.post(API_URL, headers=headers, json=payload, timeout=120)

        if response.status_code == 200:
            os.makedirs("outputs", exist_ok=True)
            output_path = f"outputs/scene_{scene['scene_number']}_image.png"

            with open(output_path, "wb") as f:
                f.write(response.content)

            print(f"  Image saved: {output_path}")
            return output_path

        elif response.status_code == 503:
            print(f"  Model loading, waiting 20 seconds... (attempt {attempt+1})")
            time.sleep(20)

        else:
            print(f"  Error {response.status_code}: {response.text}")
            return None

    print("  Failed after 3 attempts")
    return None


if __name__ == "__main__":

    print("Testing image generation...")

    test_scene = {
        "scene_number": 1,
        "title": "Birth of Hope",
        "description": "A joyful family in a cozy home in Lahore. Parents smile warmly as a baby takes first steps across a sunlit room.",
        "emotion": "joy",
        "camera": "wide shot"
    }

    image_path = generate_scene_image(test_scene, "Ahmed")

    if image_path:
        print(f"\nImage created: {image_path}")
        print("Run 'explorer outputs' to see your cartoon scene image!")
        print("\nImage generator is working!")
    else:
        print("\nFailed - check your HF_API_KEY in .env")