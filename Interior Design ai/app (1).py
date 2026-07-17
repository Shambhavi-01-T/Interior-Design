import streamlit as st
from styles import (
    ROOM_TYPES, STYLES, THEMES, MOODS, FURNITURE,
    LIGHTING, MATERIALS, COLOR_PALETTES, BUDGETS
)
from prompt_generator import generate_prompt
from image_generator import generate_image

st.set_page_config(page_title="InteriorGenAI", page_icon="🏡", layout="wide")

st.title("🏡 InteriorGenAI")
st.caption("AI-Powered Interior Design Generator")

with st.sidebar:
    st.header("Customize")
    room = st.selectbox("Room", ROOM_TYPES)
    style = st.selectbox("Style", STYLES)
    theme = st.selectbox("Theme", THEMES)
    mood = st.selectbox("Mood", MOODS)
    furniture = st.selectbox("Furniture", FURNITURE)
    lighting = st.selectbox("Lighting", LIGHTING)
    material = st.selectbox("Material", MATERIALS)
    palette_name = st.selectbox("Color Palette", list(COLOR_PALETTES.keys()))
    budget = st.selectbox("Budget", BUDGETS)
    plants = st.checkbox("Indoor Plants", True)
    smart = st.checkbox("Smart Home", False)

uploaded = st.file_uploader("Optional: Upload a room image (future redesign feature)", type=["png","jpg","jpeg"])

if st.button("✨ Generate Interior"):
    prompt = generate_prompt(
        room_type=room,
        style=style,
        theme=theme,
        mood=mood,
        furniture=furniture,
        lighting=lighting,
        materials=material,
        color_palette=", ".join(COLOR_PALETTES[palette_name]),
        budget=budget,
        plants=plants,
        smart_home=smart,
    )

    with st.expander("Generated Prompt"):
        st.code(prompt)

    with st.spinner("Generating image..."):
        try:
            image = generate_image(prompt)
            st.image(image, use_container_width=True)

            import io
            buf = io.BytesIO()
            image.save(buf, format="PNG")
            st.download_button(
                "📥 Download Image",
                data=buf.getvalue(),
                file_name="interior_design.png",
                mime="image/png",
            )
        except Exception as e:
            st.error(str(e))

st.info("Tip: Configure HUGGINGFACE_API_TOKEN in your .env (local) or Streamlit Secrets (deployment).")
