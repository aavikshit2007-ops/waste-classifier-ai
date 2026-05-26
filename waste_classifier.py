"""
Waste Classifier AI
====================
Classifies waste from images using Google's Gemini Vision API.
Author: Avikshit Aryan
GitHub: https://github.com/aavikshit2007-ops
"""

import os
import sys
import base64
import json
import urllib.request
import urllib.error
from pathlib import Path

# ── CONFIG ──────────────────────────────────────────────────────────────────
GEMINI_API_KEY = "AIzaSyAgAK6KZwCmYwxaDJKTo_PFpS0DuynnGzo"   # ← replace with your key
GEMINI_API_URL = (
    "https://generativelanguage.googleapis.com/v1beta/models/"
    "gemini-2.5-flash:generateContent?key=" + GEMINI_API_KEY
)

SUPPORTED_FORMATS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}

WASTE_CATEGORIES = {
    "Recyclable": "♻️",
    "Organic":    "🌿",
    "Hazardous":  "⚠️",
    "Electronic": "💻",
    "Non-Recyclable": "🗑️",
    "Unknown":    "❓",
}

PROMPT = """
You are a professional waste classification AI system.
Analyze this image and classify the waste shown.

Respond ONLY in this exact JSON format (no extra text):
{
  "category": "<one of: Recyclable, Organic, Hazardous, Electronic, Non-Recyclable, Unknown>",
  "item_detected": "<what you see, e.g. 'Plastic bottle', 'Food scraps', 'Old battery'>",
  "confidence": "<High / Medium / Low>",
  "disposal_tip": "<one practical sentence on how to dispose this properly>",
  "recyclable": <true or false>,
  "environmental_impact": "<one sentence on why proper disposal matters for this item>"
}
"""

# ── HELPERS ──────────────────────────────────────────────────────────────────

def print_banner():
    print("\n" + "═" * 58)
    print("   ♻️   WASTE CLASSIFIER AI   |   by Avikshit Aryan")
    print("═" * 58)

def print_result(data: dict, image_name: str):
    cat  = data.get("category", "Unknown")
    item = data.get("item_detected", "—")
    conf = data.get("confidence", "—")
    tip  = data.get("disposal_tip", "—")
    eco  = data.get("environmental_impact", "—")
    rec  = data.get("recyclable", False)
    icon = WASTE_CATEGORIES.get(cat, "❓")

    print(f"\n  📷  Image       : {image_name}")
    print(f"  {icon}  Category    : {cat}")
    print(f"  🔍  Item Found  : {item}")
    print(f"  📊  Confidence  : {conf}")
    print(f"  ♻️   Recyclable  : {'Yes ✅' if rec else 'No ❌'}")
    print(f"\n  💡  Disposal Tip:")
    print(f"      {tip}")
    print(f"\n  🌍  Environmental Impact:")
    print(f"      {eco}")
    print("\n" + "─" * 58)

def encode_image(path: str) -> tuple[str, str]:
    """Return (base64_data, mime_type)."""
    ext = Path(path).suffix.lower()
    mime_map = {
        ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
        ".png": "image/png",  ".webp": "image/webp",
        ".bmp": "image/bmp",
    }
    mime = mime_map.get(ext, "image/jpeg")
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8"), mime

def classify_image(image_path: str) -> dict:
    """Send image to Gemini API and return parsed result."""
    b64, mime = encode_image(image_path)

    payload = json.dumps({
        "contents": [{
            "parts": [
                {"text": PROMPT},
                {"inline_data": {"mime_type": mime, "data": b64}}
            ]
        }]
    }).encode("utf-8")

    req = urllib.request.Request(
        GEMINI_API_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(req) as resp:
        raw = json.loads(resp.read().decode("utf-8"))

    text = raw["candidates"][0]["content"]["parts"][0]["text"].strip()
    # Strip markdown code fences if present
    if text.startswith("```"):
        text = "\n".join(text.split("\n")[1:])
    if text.endswith("```"):
        text = "\n".join(text.split("\n")[:-1])

    return json.loads(text.strip())

def save_result(data: dict, image_path: str):
    """Save classification result to a JSON file."""
    out_path = Path(image_path).stem + "_result.json"
    with open(out_path, "w") as f:
        json.dump(data, f, indent=2)
    print(f"  💾  Result saved : {out_path}")

# ── MAIN ─────────────────────────────────────────────────────────────────────

def main():
    print_banner()

    # Accept image path from command line or prompt user
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
    else:
        print("\n  Enter the path to a waste image (e.g. image.jpg):")
        image_path = input("  > ").strip().strip('"')

    # Validate file
    path = Path(image_path)
    if not path.exists():
        print(f"\n  ❌ Error: File not found — '{image_path}'")
        sys.exit(1)
    if path.suffix.lower() not in SUPPORTED_FORMATS:
        print(f"\n  ❌ Error: Unsupported format. Use: {', '.join(SUPPORTED_FORMATS)}")
        sys.exit(1)

    print(f"\n  🔄 Analysing image, please wait...")

    try:
        result = classify_image(str(path))
        print_result(result, path.name)
        save_result(result, str(path))
    except urllib.error.HTTPError as e:
        print(f"\n  ❌ API Error {e.code}: {e.reason}")
        print("     Check your GEMINI_API_KEY in waste_classifier.py")
    except json.JSONDecodeError:
        print("\n  ❌ Could not parse AI response. Try again.")
    except Exception as e:
        print(f"\n  ❌ Unexpected error: {e}")

if __name__ == "__main__":
    main()
