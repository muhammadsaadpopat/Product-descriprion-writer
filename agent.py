from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_product_copy(product_name, features, audience, brand_name, platform):

    prompt = f"""You are an expert e-commerce copywriter specializing in {platform}.

Brand: {brand_name}
Product: {product_name}
Features: {features}
Target audience: {audience}
Platform: {platform}

Generate the following in clean structured format:

## PRODUCT TITLE
Write one high-converting product title optimized for {platform}

## PRODUCT DESCRIPTION
Write a persuasive 3-4 sentence product description focused on benefits and emotions

## AD COPY VARIATIONS
Write 3 short ad copy variations:
- Variation 1: Benefit-focused
- Variation 2: Emotion-focused
- Variation 3: Direct and urgent

Keep tone professional, conversion-focused, and platform-appropriate."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content