from gtts import gTTS
import os
from dotenv import load_dotenv

load_dotenv()

def generate_narration(text: str, scene_number: int) -> str:

    print(f"  Generating voice for scene {scene_number}...")

    tts = gTTS(text=text, lang='en', slow=False)

    os.makedirs("outputs", exist_ok=True)
    output_path = f"outputs/narration_scene_{scene_number}.mp3"

    tts.save(output_path)

    print(f"  Saved: {output_path}")
    return output_path


def generate_all_narrations(scenes: list) -> list:

    print("Generating voice narrations for all scenes...")
    narration_paths = []

    for scene in scenes:
        path = generate_narration(
            text=scene['narration'],
            scene_number=scene['scene_number']
        )
        narration_paths.append(path)

    return narration_paths


if __name__ == "__main__":

    print("Testing voice generation...")

    path = generate_narration(
        text="In a small town full of colour and noise, a little hero took their very first steps into the world. The future was bright and full of promise.",
        scene_number=1
    )

    print(f"\nVoice file created: {path}")
    print("Go to outputs folder and open narration_scene_1.mp3 to hear it!")
    print("\nVoice generator is working!")