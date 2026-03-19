#!/usr/bin/env python3
# app.py
# Bibimge - Binance Image Generator AI Agent
# Automatically stamps REAL Binance logo on every generated image

import os
import sys
import json
import argparse
from PIL import Image, ImageDraw, ImageFont

from prompt_transformer import transform_prompt, transform_prompt_advanced
from image_skill import generate_image

BANNER = """
╔══════════════════════════════════════════════════════╗
║                                                      ║
║   ██████╗ ██╗██████╗ ██╗███╗   ███╗ ██████╗ ███████╗ ║
║   ██╔══██╗██║██╔══██╗██║████╗ ████║██╔════╝ ██╔════╝ ║
║   ██████╔╝██║██████╔╝██║██╔████╔██║██║  ███╗█████╗   ║
║   ██╔══██╗██║██╔══██╗██║██║╚██╔╝██║██║   ██║██╔══╝   ║
║   ██████╔╝██║██████╔╝██║██║ ╚═╝ ██║╚██████╔╝███████╗ ║
║   ╚═════╝ ╚═╝╚═════╝ ╚═╝╚═╝     ╚═╝ ╚═════╝ ╚══════╝ ║
║                                                      ║
║         Binance Image Generator AI Agent             ║
║         Turn any idea into a Binance universe        ║
╚══════════════════════════════════════════════════════╝
"""

YELLOW = (243, 186, 47)


def stamp_binance_logo(image_path: str, logo_path: str = "binance_logo.png") -> str:
    """
    Stamps the real Binance logo onto the generated image in 3 positions:
    1. Bottom-right corner (solid, main branding)
    2. Top-left corner (small)
    3. Center (large watermark, semi-transparent)
    """
    print(f"[Bibimge] 🟡 Stamping Binance logo onto image...")

    # Open generated image
    img = Image.open(image_path).convert("RGBA")
    W, H = img.size

    # Check logo file exists
    if not os.path.exists(logo_path):
        print(f"[Bibimge] ⚠️ Logo file not found at {logo_path}, skipping stamp.")
        img.convert("RGB").save(image_path)
        return image_path

    # Open the Binance logo
    logo = Image.open(logo_path).convert("RGBA")

    # ── 1. CENTER WATERMARK (large, transparent) ──
    wm_size = int(min(W, H) * 0.45)
    logo_wm = logo.resize((wm_size, wm_size), Image.LANCZOS)
    # Make it semi-transparent
    r, g, b, a = logo_wm.split()
    a = a.point(lambda x: int(x * 0.15))  # 15% opacity
    logo_wm.putalpha(a)
    wm_x = (W - wm_size) // 2
    wm_y = (H - wm_size) // 2
    img.paste(logo_wm, (wm_x, wm_y), logo_wm)

    # ── 2. BOTTOM RIGHT CORNER (solid, main) ──
    br_size = int(min(W, H) * 0.12)
    logo_br = logo.resize((br_size, br_size), Image.LANCZOS)
    margin = 14
    br_x = W - br_size - margin
    br_y = H - br_size - margin
    img.paste(logo_br, (br_x, br_y), logo_br)

    # Add "BINANCE" text next to bottom right logo
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 16)
    except:
        font = ImageFont.load_default()
    text_x = br_x - 85
    text_y = br_y + (br_size // 2) - 8
    draw.text((text_x + 1, text_y + 1), "BINANCE", font=font, fill=(0, 0, 0, 200))
    draw.text((text_x, text_y), "BINANCE", font=font, fill=(*YELLOW, 255))

    # ── 3. TOP LEFT CORNER (small) ──
    tl_size = int(min(W, H) * 0.08)
    logo_tl = logo.resize((tl_size, tl_size), Image.LANCZOS)
    img.paste(logo_tl, (margin, margin), logo_tl)

    # Add "BINANCE" text next to top left logo
    tl_text_x = margin + tl_size + 6
    tl_text_y = margin + (tl_size // 2) - 7
    draw.text((tl_text_x + 1, tl_text_y + 1), "BINANCE", font=font, fill=(0, 0, 0, 180))
    draw.text((tl_text_x, tl_text_y), "BINANCE", font=font, fill=(*YELLOW, 255))

    # ── 4. Bottom bar branding ──
    bar_h = 28
    draw.rectangle([0, H - bar_h, W, H], fill=(0, 0, 0, 180))
    draw.text((W // 2, H - bar_h // 2), "BIBIMGE • BINANCE IMAGE GENERATOR • #F3BA2F",
              font=font, fill=(*YELLOW, 200), anchor="mm")

    # Save final image
    final = img.convert("RGB")
    final.save(image_path, quality=95)
    print(f"[Bibimge] ✅ Binance logo stamped successfully!")
    return image_path


def load_config() -> dict:
    config_path = os.path.join(os.path.dirname(__file__), "config.json")
    with open(config_path, "r") as f:
        return json.load(f)


def check_environment():
    token = os.environ.get("HF_API_TOKEN")
    if not token:
        print("\n❌ ERROR: HF_API_TOKEN is not set.")
        print("\nTo fix this, run:")
        print("  Windows PowerShell: $env:HF_API_TOKEN=\"your_token_here\"")
        print("\nGet your free token at: https://huggingface.co/settings/tokens")
        sys.exit(1)
    print(f"[Bibimge] ✅ HuggingFace token detected (ending in ...{token[-4:]})")


def run_agent(user_prompt: str, config: dict) -> dict:
    use_advanced = config["agent"]["use_advanced_transformer"]
    save_locally = config["image_generation"]["save_locally"]
    output_dir = config["image_generation"]["output_dir"]

    print(f"\n[Bibimge] 📝 User prompt: \"{user_prompt}\"")

    # Transform prompt to Binance theme
    if use_advanced:
        binance_prompt = transform_prompt_advanced(user_prompt)
    else:
        binance_prompt = transform_prompt(user_prompt)

    print(f"[Bibimge] 🔄 Transformed prompt:\n  {binance_prompt}")

    # Generate image
    result = generate_image(
        prompt=binance_prompt,
        save_locally=save_locally,
        output_dir=output_dir
    )

    # Stamp Binance logo onto generated image
    if result["success"] and result.get("local_path"):
        logo_path = os.path.join(os.path.dirname(__file__), "binance_logo.png")
        stamp_binance_logo(result["local_path"], logo_path)

    return result


def run_interactive(config: dict):
    print(BANNER)
    print("Type your prompt and press ENTER to generate a Binance-themed image.")
    print("Type 'quit' or 'exit' to stop.\n")

    while True:
        try:
            user_input = input("🟡 Enter prompt > ").strip()

            if user_input.lower() in ("quit", "exit", "q"):
                print("\n[Bibimge] Goodbye! 🟡")
                break

            if not user_input:
                print("[Bibimge] Please enter a prompt.\n")
                continue

            result = run_agent(user_input, config)

            print("\n" + "="*60)
            print("✅ GENERATION COMPLETE")
            print("="*60)
            if result["success"]:
                print(f"💾 Saved to: {result['local_path']}")
                print(f"📁 Open folder: {os.path.abspath(config['image_generation']['output_dir'])}")
            else:
                print(f"❌ Generation failed: {result.get('error', 'Unknown error')}")
            print("="*60 + "\n")

        except KeyboardInterrupt:
            print("\n\n[Bibimge] Interrupted. Goodbye! 🟡")
            break


def parse_args():
    parser = argparse.ArgumentParser(description="Bibimge - Binance Image Generator")
    parser.add_argument("--prompt", "-p", type=str, default=None)
    parser.add_argument("--no-save", action="store_true")
    parser.add_argument("--output-dir", "-o", type=str, default=None)
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    config = load_config()

    if args.no_save:
        config["image_generation"]["save_locally"] = False
    if args.output_dir:
        config["image_generation"]["output_dir"] = args.output_dir

    check_environment()

    if args.prompt:
        print(BANNER)
        result = run_agent(args.prompt, config)
        if result["success"]:
            print(f"💾 Saved to: {result['local_path']}")
        else:
            print(f"❌ Failed: {result.get('error')}")
    else:
        run_interactive(config)
