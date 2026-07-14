from src.config import DESTINATION_NAME, BOT_NAME, CONTACT_EMAIL

def get_welcome_message():
    return f"""## Welcome to {BOT_NAME}! ✈️

Hello traveler! 👋 We're excited to have you on board. This is your AI travel companion to help answer your questions about **{DESTINATION_NAME}** — places to visit, itineraries, local tips, and more.

This tool can help answer any general questions you have about {DESTINATION_NAME}, including:
Places to visit, local rules & etiquette, timings, packing tips, and trip planning.

### Warnings
- Remember this is just an AI, so please verify prices, visa rules, and timings on official sources before booking. If you have doubts, please contact {CONTACT_EMAIL}.

Looking forward to planning your {DESTINATION_NAME} trip with you! 😊

### Get started!
Type your travel question below to begin — for example, "What should I pack for {DESTINATION_NAME} in December?"
"""