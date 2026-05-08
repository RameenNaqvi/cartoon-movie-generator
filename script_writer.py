from groq import Groq
import json
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_movie_script(biography: str, person_name: str) -> dict:

    prompt = f"""
You are a professional movie screenwriter. Take this person's life biography and turn it into 
a 3-minute animated short film script. The film should feel emotional and cinematic.

Person's name: {person_name}
Biography: {biography}

Create exactly 6 scenes. Return ONLY a valid JSON array, nothing else, no extra text.

Each scene must have these exact fields:
- scene_number: number from 1 to 6
- title: short title of the scene
- act: "Act 1 - Childhood" or "Act 2 - Struggles" or "Act 3 - Triumph"
- description: describe what we SEE happening, movements, emotions (2 sentences)
- emotion: one word only - joy, sadness, fear, hope, love, or triumph
- characters: list of character names in this scene
- narration: the voice-over narration for this scene (2 sentences, poetic)
- camera: one of these - close-up, wide shot, over the shoulder, aerial

Return ONLY the JSON array. No other text before or after it.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=2000
    )

    response_text = response.choices[0].message.content.strip()

    if response_text.startswith("```"):
        response_text = response_text.split("```")[1]
        if response_text.startswith("json"):
            response_text = response_text[4:]

    scenes = json.loads(response_text)

    script = {
        "person_name": person_name,
        "total_scenes": len(scenes),
        "scenes": scenes
    }

    return script


if __name__ == "__main__":

    test_bio = """
    I was born in Lahore in 1995. My father was a teacher and my mother a nurse. 
    We were not rich but we were happy. At age 10 my father lost his job and things 
    got very hard. I worked part time at 15 to help the family. At 18 I got a 
    scholarship to university studying computer science. I almost quit in second year 
    because I failed two exams. My professor believed in me and I continued. 
    I graduated and got a job at a tech company. Today I am building my own startup.
    """

    print("Testing Groq API...")
    print("Generating movie script...\n")

    script = generate_movie_script(test_bio, "Ahmed")

    print(f"SUCCESS! Script generated!")
    print(f"Total scenes: {script['total_scenes']}")
    print("\nYour scenes:")
    for scene in script['scenes']:
        print(f"  Scene {scene['scene_number']}: {scene['title']} - emotion: {scene['emotion']}")

    os.makedirs("outputs", exist_ok=True)
    with open("outputs/test_script.json", "w") as f:
        json.dump(script, f, indent=2)

    print("\nFull script saved to outputs/test_script.json")
    print("\nGroq is working!")