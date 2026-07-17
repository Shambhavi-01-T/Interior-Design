
# InteriorGenAI

AI-powered Interior Design Generator built with Streamlit.

## Features

- Generate photorealistic interior concepts
- Customize room, style, theme, mood, furniture, lighting, materials, colors, and budget
- Download generated images
- Prompt generation engine
- Hugging Face Inference API integration
- Ready for Streamlit Community Cloud

## Project Structure

```
InteriorGenAI/
├── app.py
├── styles.py
├── prompt_generator.py
├── image_generator.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup

### 1. Clone

```bash
git clone https://github.com/yourusername/InteriorGenAI.git
cd InteriorGenAI
```

### 2. Install

```bash
pip install -r requirements.txt
```

### 3. Configure

Copy `.env.example` to `.env` and set:

```
HUGGINGFACE_API_TOKEN=YOUR_TOKEN
IMAGE_MODEL=stabilityai/stable-diffusion-xl-base-1.0
```

### 4. Run

```bash
streamlit run app.py
```

## Streamlit Cloud Deployment

1. Push the project to GitHub.
2. Create a new app on Streamlit Community Cloud.
3. Select the repository and `app.py`.
4. Add these secrets:

```
HUGGINGFACE_API_TOKEN="YOUR_TOKEN"
IMAGE_MODEL="stabilityai/stable-diffusion-xl-base-1.0"
```

5. Deploy.

## Future Improvements

- FLUX support
- ControlNet room redesign
- Multiple image generation
- Saved history
- User authentication
- Cost estimation
- Furniture recommendations

## License

MIT
