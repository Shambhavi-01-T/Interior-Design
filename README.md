# 🏡 InteriorGen AI – Streamlit Edition

> **AI-Powered Interior Design Generator**
> Generate beautiful, customizable interior designs using AI with an intuitive Streamlit interface.

---

# 📌 Project Overview

InteriorGen AI is a Streamlit-based web application that enables users to create photorealistic interior design concepts by selecting room characteristics or uploading an existing room image.

The application combines:

* AI Image Generation
* Prompt Engineering
* Machine Learning (Future)
* Computer Vision (Future)
* Interior Design Intelligence

Users can customize room styles, colors, furniture, lighting, themes, and more without writing prompts manually.

---

# 🎯 Project Goals

* Generate high-quality interior design images.
* Support multiple room types and design styles.
* Allow extensive user customization.
* Preserve room structure when redesigning uploaded images.
* Provide a simple, responsive web interface.
* Be deployable on Streamlit Community Cloud.

---

# 🖥️ Tech Stack

## Frontend

* Streamlit

## Backend

* Python

## AI Libraries

* Diffusers
* Transformers
* Torch
* Pillow
* OpenCV
* NumPy

## Future ML

* Scikit-learn
* XGBoost
* TensorFlow / PyTorch

---

# 📂 Project Structure

```text
InteriorGenAI/

│
├── app.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── assets/
│
├── outputs/
│
├── uploads/
│
├── models/
│
├── prompts/
│
├── utils/
│   ├── prompt_generator.py
│   ├── image_generator.py
│   ├── preprocess.py
│   ├── styles.py
│   ├── config.py
│   └── helpers.py
│
└── sample_images/
```

---

# ✨ Features

## Room Types

* Living Room
* Bedroom
* Kitchen
* Bathroom
* Dining Room
* Home Office
* Balcony
* Hallway
* Kids Room

---

## Design Styles

* Modern
* Scandinavian
* Japandi
* Vintage
* Rustic
* Luxury
* Contemporary
* Industrial
* Bohemian
* Minimalist

---

## Mood

* Cozy
* Elegant
* Warm
* Bright
* Romantic
* Calm
* Nature Inspired

---

## Theme

* Vintage
* Classic
* Nordic
* Cottage
* Farmhouse
* Coastal
* Zen
* European

---

## Furniture

* Minimal
* Wooden
* Modular
* Luxury
* Industrial
* Classic

---

## Materials

* Wood
* Marble
* Granite
* Concrete
* Brick
* Ceramic
* Stone
* Glass

---

## Lighting

* Natural
* Warm White
* Ambient
* Pendant
* LED Strip
* Chandelier

---

## Additional Options

* Indoor Plants
* Hidden Storage
* Smart Home
* Wall Panels
* Rugs
* Decorative Artwork

---

# 🧠 Workflow

```text
User Opens App
        │
        ▼
Select Room Type
        │
        ▼
Choose Style
        │
        ▼
Choose Theme
        │
        ▼
Select Furniture
        │
        ▼
Choose Lighting
        │
        ▼
Choose Colors
        │
        ▼
Generate AI Prompt
        │
        ▼
Image Generation Model
        │
        ▼
Display Generated Interior
        │
        ▼
Download Image
```

---

# 📤 Upload Mode

Users can upload a room image.

The AI should:

* Preserve room dimensions
* Preserve walls
* Preserve windows
* Preserve doors
* Preserve room layout

Only redesign:

* Furniture
* Colors
* Decor
* Materials
* Lighting
* Theme

---

# 🤖 AI Prompt Template

The application automatically creates prompts based on user selections.

Example:

```text
Ultra realistic Scandinavian living room with cozy vintage aesthetics, warm natural lighting, oak wooden flooring, cream walls, beige sofa, indoor plants, hidden storage, premium furniture, photorealistic architectural visualization, HDR, 8K quality.
```

---

# 🚀 Future Machine Learning

Future versions will include:

* Prompt recommendation model
* Interior style recommendation
* Furniture recommendation
* Automatic color harmony
* LoRA fine-tuning
* ControlNet for room-preserving redesign
* Personalized design suggestions

---

# 📦 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/InteriorGenAI.git
```

Move into the project directory:

```bash
cd InteriorGenAI
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

# 🌐 Deployment (Streamlit Community Cloud)

1. Push the project to GitHub.
2. Ensure `app.py` is in the repository root.
3. Add all dependencies to `requirements.txt`.
4. Store API keys in **Streamlit Secrets** (do not commit them).
5. Sign in to Streamlit Community Cloud.
6. Create a new app and connect your GitHub repository.
7. Set the main file to `app.py`.
8. Deploy the application.

---

# 📋 Requirements

Typical libraries include:

* streamlit
* torch
* diffusers
* transformers
* pillow
* opencv-python
* numpy
* requests
* python-dotenv

---

# 📈 Future Enhancements

* AI floor planner
* Cost estimation
* Furniture shopping recommendations
* Multi-room generation
* 3D visualization
* Virtual walkthrough
* AR preview
* Voice-controlled design
* User authentication
* Saved projects
* Design history
* PDF export

---

# 🎯 Vision

InteriorGen AI aims to provide an intuitive platform where anyone can generate professional-quality interior design concepts using AI, customizable design options, and a simple web interface that is accessible from any browser.

