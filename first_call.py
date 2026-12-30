from dotenv import load_dotenv
from google import genai

load_dotenv()  # loads GEMINI_API_KEY from .env
client = genai.Client()

interaction = client.interactions.create(
    model="gemini-helium",
    input="You are a senior data engineer. In exactly 4 bullet points, explain why data pipelines matter for AI applications. Keep each bullet under 12 words.",
)

print(interaction.output_text)
print("Usage:", getattr(interaction, "usage", "not reported"))