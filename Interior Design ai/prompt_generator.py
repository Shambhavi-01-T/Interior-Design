"""
prompt_generator.py
Generates optimized prompts for interior image generation.
"""

def generate_prompt(
    room_type,
    style,
    theme,
    mood,
    furniture,
    lighting,
    materials,
    color_palette,
    budget,
    plants=False,
    smart_home=False,
):
    extras = []

    if plants:
        extras.append("lush indoor plants")

    if smart_home:
        extras.append("integrated smart home features")

    extras_text = ", ".join(extras) if extras else "clean clutter-free layout"

    prompt = f"""
Ultra realistic {style.lower()} {room_type.lower()} with a {theme.lower()} theme.

Mood:
{mood}

Furniture:
{furniture}

Materials:
{materials}

Color Palette:
{color_palette}

Lighting:
{lighting}

Budget:
{budget}

Additional Features:
{extras_text}

Requirements:
- Magazine-quality interior photography
- Architectural visualization
- Photorealistic
- Wide-angle lens
- HDR
- Soft natural shadows
- Premium textures
- Physically accurate materials
- Realistic furniture proportions
- Functional layout
- 8K quality
- Ray tracing
- Global illumination
- Highly detailed
"""

    return prompt.strip()


if __name__ == "__main__":
    print(
        generate_prompt(
            room_type="Living Room",
            style="Scandinavian",
            theme="Vintage",
            mood="Cozy",
            furniture="Wooden",
            lighting="Warm Natural Light",
            materials="Oak Wood and Marble",
            color_palette="Beige, Olive Green, Walnut",
            budget="Premium",
            plants=True,
            smart_home=True,
        )
    )
