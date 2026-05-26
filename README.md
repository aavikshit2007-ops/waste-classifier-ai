# ♻️ Waste Classifier AI

> An AI-powered waste classification tool that identifies waste type from images and provides smart disposal recommendations — built with Python and Google Gemini Vision API.

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python)
![AI](https://img.shields.io/badge/AI-Gemini%20Vision-orange?style=flat-square&logo=google)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)

---

## 🌍 About The Project

**Waste Classifier AI** is a command-line tool that uses Google's Gemini Vision AI to analyse images of waste and classify them into the correct disposal category. It also gives actionable disposal tips and explains the environmental impact — making it a practical tool for promoting sustainable waste management.

This project is an extension of the **Waste2Worth** concept from Smart India Hackathon 2025 (Internal Round), Dr. Harisingh Gour Vishwavidyalaya, Sagar.

---

## ✨ Features

- 🔍 **Smart Detection** — Identifies what the waste item is from just a photo
- ♻️ **5 Waste Categories** — Recyclable, Organic, Hazardous, Electronic, Non-Recyclable
- 📊 **Confidence Score** — High / Medium / Low confidence rating
- 💡 **Disposal Tips** — Tells you exactly how to dispose the item correctly
- 🌍 **Environmental Impact** — Explains why proper disposal matters
- 💾 **Auto-save Results** — Saves output as a JSON file
- 🖼️ **Multiple Formats** — Supports JPG, PNG, WEBP, BMP images
- ⚡ **No heavy libraries** — Uses only Python standard library

---

## 📸 Example Output

```
══════════════════════════════════════════════════════════
   ♻️   WASTE CLASSIFIER AI   |   by Avikshit Aryan
══════════════════════════════════════════════════════════

  🔄 Analysing image, please wait...

  📷  Image       : plastic_bottle.jpg
  ♻️   Category    : Recyclable
  🔍  Item Found  : Plastic water bottle (PET)
  📊  Confidence  : High
  ♻️   Recyclable  : Yes ✅

  💡  Disposal Tip:
      Rinse the bottle, remove the cap, crush it flat,
      and place it in your blue recycling bin.

  🌍  Environmental Impact:
      Plastic bottles take up to 450 years to decompose;
      recycling one saves enough energy to power a light
      bulb for 6 hours.

──────────────────────────────────────────────────────────
  💾  Result saved : plastic_bottle_result.json
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- A free Google Gemini API key

### 1. Get Your Free Gemini API Key
1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Sign in with your Google account
3. Click **"Create API Key"** — it's completely free

### 2. Clone the Repository
```bash
git clone https://github.com/aavikshit2007-ops/waste-classifier-ai.git
cd waste-classifier-ai
```

### 3. Add Your API Key
Open `waste_classifier.py` and replace line 18:
```python
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY_HERE"
```
with your actual key:
```python
GEMINI_API_KEY = "AIza...your_key_here..."
```

### 4. Run It
```bash
# Pass image directly
python waste_classifier.py plastic_bottle.jpg

# Or run and it will ask for the image path
python waste_classifier.py
```

---

## 📁 Project Structure

```
waste-classifier-ai/
│
├── waste_classifier.py    # Main script — core classification logic
├── sample_output.json     # Example of what the output JSON looks like
├── requirements.txt       # Dependencies (only Python standard library!)
└── README.md              # Project documentation
```

---

## 🗂️ Waste Categories

| Category | Icon | Examples |
|----------|------|---------|
| Recyclable | ♻️ | Plastic bottles, paper, cardboard, glass |
| Organic | 🌿 | Food scraps, fruit peels, leaves |
| Hazardous | ⚠️ | Batteries, paint, chemicals, medicines |
| Electronic | 💻 | Old phones, cables, circuit boards |
| Non-Recyclable | 🗑️ | Styrofoam, dirty plastic, mixed waste |

---

## 🛠️ Tech Stack

| Technology | Purpose |
|-----------|---------|
| Python 3.8+ | Core programming language |
| Google Gemini 2.5 Flash | Vision AI for image analysis |
| urllib | HTTP requests (no extra installs) |
| base64 | Image encoding for API |
| JSON | Data parsing and output |

---

## 🔮 Future Improvements

- [ ] Web interface using Flask
- [ ] Batch processing of multiple images
- [ ] Camera/webcam real-time classification
- [ ] Integration with Arduino for smart dustbin hardware
- [ ] Mobile app version

---

## 👨‍💻 Author

**Avikshit Aryan**
- 🎓 B.Tech ECE (AI/ML) — Dr. Harisingh Gour Vishwavidyalaya, Sagar
- 💼 [LinkedIn](https://www.linkedin.com/in/avikshit-aryan-a3b3333b1)
- 🐙 [GitHub](https://github.com/aavikshit2007-ops)
- 📧 a.avikshit2007@gmail.com

---

## 📄 License

This project is licensed under the MIT License — feel free to use and build on it.

---

> *"Turning waste data into smart decisions — one image at a time."*
