# image_skill.py
# Generates images using Hugging Face Router API (FREE)

import os
import time
import requests

# Updated Hugging Face Router URL (new API endpoint)
HF_API_URL = "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-xl-base-1.0"


def generate_image(prompt: str, save_locally: bool = True, output_dir: str = "outputs") -> dict:
    api_token = os.environ.get("HF_API_TOKEN")
    if not api_token:
        raise EnvironmentError("HF_API_TOKEN not set.\nRun: $env:HF_API_TOKEN=\"your_token_here\"")

    print(f"\n[Bibimge] Sending prompt to Hugging Face SDXL (FREE)...")
    print(f"[Bibimge] Prompt: {prompt[:120]}...")

    headers = {
        "Authorization": f"Bearer {api_token}",
        "Content-Type": "application/json"
    }

    payload = {
        "inputs": prompt,
        "parameters": {
            "negative_prompt": "blurry, low quality, watermark, text, nsfw, bad anatomy, deformed",
            "width": 1024,
            "height": 576,
            "num_inference_steps": 30,
            "guidance_scale": 7.5,
        },
        "options": {
            "wait_for_model": True
        }
    }

    for attempt in range(3):
        try:
            print(f"[Bibimge] Attempt {attempt + 1}/3 ...")
            response = requests.post(HF_API_URL, headers=headers, json=payload, timeout=120)

            if response.status_code == 503:
                print(f"[Bibimge] Model is loading, waiting 20s...")
                time.sleep(20)
                continue

            if response.status_code == 200:
                print(f"[Bibimge] ✅ Image generated successfully!")
                local_path = None
                if save_locally:
                    local_path = save_image(response.content, output_dir)
                return {"url": local_path, "local_path": local_path, "success": True}
            else:
                print(f"[Bibimge] ❌ Error {response.status_code}: {response.text}")
                return {"url": None, "local_path": None, "success": False, "error": f"HTTP {response.status_code}: {response.text}"}

        except requests.exceptions.Timeout:
            print(f"[Bibimge] ⏱ Timeout on attempt {attempt + 1}, retrying...")
            continue
        except Exception as e:
            return {"url": None, "local_path": None, "success": False, "error": str(e)}

    return {"url": None, "local_path": None, "success": False, "error": "Failed after 3 attempts. Try again in 1 minute."}


def save_image(image_bytes: bytes, output_dir: str = "outputs") -> str:
    os.makedirs(output_dir, exist_ok=True)
    timestamp = int(time.time())
    filename = f"bibimge_{timestamp}.png"
    filepath = os.path.join(output_dir, filename)
    print(f"[Bibimge] Saving image to: {filepath}")
    with open(filepath, "wb") as f:
        f.write(image_bytes)
    print(f"[Bibimge] ✅ Image saved: {filepath}")
    return filepath
