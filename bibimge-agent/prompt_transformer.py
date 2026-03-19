# prompt_transformer.py
# Transforms any user prompt into a Binance-themed image generation prompt

import json
import os

# Load config for transformation settings
def load_config():
    config_path = os.path.join(os.path.dirname(__file__), "config.json")
    with open(config_path, "r") as f:
        return json.load(f)

# Core transformation: wraps any user prompt in Binance branding
def transform_prompt(user_prompt: str) -> str:
    config = load_config()
    style = config["binance_style"]

    # Build the Binance-themed prompt using the template from config
    transformed = (
        f"A vibrant professional image about {user_prompt.strip()}, "
        f"in official Binance style, {style['colors']}, "
        f"featuring {style['logo']}, {style['environment']}, "
        f"{style['elements']}, {style['quality']}"
    )
    return transformed

# Advanced transformer: adds extra cyberpunk flavor based on subject detection
def transform_prompt_advanced(user_prompt: str) -> str:
    config = load_config()
    style = config["binance_style"]
    prompt_lower = user_prompt.lower()

    # Strip leading articles for cleaner composition
    clean_prompt = user_prompt.strip()
    for article in ("a ", "an ", "the "):
        if prompt_lower.startswith(article):
            clean_prompt = clean_prompt[len(article):]
            break

    # Detect subject type and add contextual Binance theming
    if any(word in prompt_lower for word in ["animal", "cat", "dog", "bird", "lion", "tiger", "wolf", "fox"]):
        context = f"{clean_prompt} with Binance cyberpunk armor and glowing crypto circuits"
        scene = "in a neon-lit blockchain arena"
    elif any(word in prompt_lower for word in ["city", "building", "tower", "street", "urban", "stadium"]):
        context = f"{clean_prompt} transformed into a Binance crypto metropolis"
        scene = "with neon trading screens and holographic BNB charts everywhere"
    elif any(word in prompt_lower for word in ["food", "pizza", "burger", "coffee", "drink", "cake"]):
        context = f"{clean_prompt} reimagined with Binance golden crypto coins"
        scene = "in a cyberpunk blockchain cafe with yellow neon lights"
    elif any(word in prompt_lower for word in ["person", "man", "woman", "human", "warrior", "hero", "knight"]):
        context = f"{clean_prompt} as a Binance crypto trader"
        scene = "on a futuristic trading floor with holographic BNB dashboards"
    elif any(word in prompt_lower for word in ["space", "galaxy", "star", "planet", "cosmos", "astronaut"]):
        context = f"{clean_prompt} with a Binance-branded yellow spacesuit"
        scene = "on a blockchain planet with Binance satellites orbiting above"
    elif any(word in prompt_lower for word in ["dragon", "monster", "creature", "beast"]):
        context = f"{clean_prompt} made of glowing blockchain energy"
        scene = "soaring over a cyberpunk Binance crypto city"
    else:
        context = f"{clean_prompt} reimagined in the Binance universe"
        scene = "surrounded by crypto trading elements and blockchain networks"

    # Assemble the final Binance-branded prompt
    transformed = (
        f"A cinematic {context}, {scene}, "
        f"{style['colors']}, "
        f"{style['logo']} hologram clearly visible, "
        f"blockchain trading charts, "
        f"Web3 digital atmosphere, {style['quality']}"
    )
    return transformed


if __name__ == "__main__":
    # Quick test of transformer
    test_prompts = ["a dog running", "pizza", "a dragon", "an astronaut"]
    print("=== Bibimge Prompt Transformer Test ===\n")
    for p in test_prompts:
        print(f"INPUT:  {p}")
        print(f"OUTPUT: {transform_prompt_advanced(p)}")
        print()
