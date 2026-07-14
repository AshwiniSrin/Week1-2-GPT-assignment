# ✈️ Travel Buddy AI

Travel Buddy AI is a conversational travel assistant built with [Chainlit](https://chainlit.io) and the OpenAI API. It answers destination-specific travel questions, analyzes uploaded images (landmarks, food, etc.), and can be reconfigured to focus on a different destination without touching its core code.

## Features

- 💬 **Conversational travel Q&A** — ask about places to visit, local etiquette, timings, packing tips, and trip planning.
- 🖼️ **Image analysis** — upload a photo (e.g. a landmark or food) and the assistant analyzes it alongside your question.
- 📍 **Configurable destination focus** — change the assistant's focus city/region by editing a single variable in `src/config.py`.
- 🧠 **Session-aware chat history** — conversation context is preserved per user session.
- 🎨 **Custom UI theming** — background imagery and styling customized via `public/app.css`.
- 🌐 **Multilingual welcome prompts** — greets users in multiple languages on chat start.

## Tech Stack

- [Chainlit](https://chainlit.io) — conversational UI framework
- [OpenAI API](https://platform.openai.com/) (GPT-4o) — text and image understanding
- Python 3.12
- `python-dotenv` — environment variable management

## Project Structure

```
├── app.py                 # Chainlit entrypoint — chat lifecycle & message handling
├── chainlit.md             # Static fallback welcome content (Chainlit convention)
├── src/
│   ├── config.py            # Central config: destination name, bot name, contact email
│   ├── prompt.py            # System instruction / rules for the assistant
│   ├── welcome.py            # Dynamic welcome message generator
│   └── llm.py               # OpenAI API calls: text Q&A and image analysis
├── public/
│   ├── app.css               # Custom UI styling (background, colors, header sizing)
│   ├── banner.jpeg            # Background/hero image
│   ├── favicon.ico
│   └── logo.png
├── .chainlit/
│   └── config.toml            # Chainlit UI & feature configuration
├── requirements.txt
├── Dockerfile
└── .env                        # API keys (not committed)
```

## Getting Started

### Prerequisites

- Python 3.12
- An OpenAI API key

### Installation

1. Clone the repository
   ```bash
   git clone https://github.com/<your-username>/travel-buddy-ai.git
   cd travel-buddy-ai
   ```

2. Create and activate a virtual environment
   ```bash
   python -m venv venv
   venv\Scripts\activate   # Windows
   source venv/bin/activate  # macOS/Linux
   ```

3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables

   Create a `.env` file in the project root:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

5. Configure your destination

   Edit `src/config.py`:
   ```python
   DESTINATION_NAME = "Goa"
   BOT_NAME = "Travel Buddy AI"
   CONTACT_EMAIL = "your-contact@example.com"
   ```

### Running the app

```bash
chainlit run app.py -w
```

The app will be available at `http://localhost:8000`.

## Customization

- **Change the focus destination** — update `DESTINATION_NAME` in `src/config.py`. This automatically updates both the welcome screen and the assistant's system instructions.
- **Update styling** — edit `public/app.css` and ensure `.chainlit/config.toml` has:
  ```toml
  [UI]
  custom_css = "/public/app.css"
  ```
- **Adjust assistant behavior/rules** — edit the `system_instruction` in `src/prompt.py`.

## Disclaimer

This assistant provides general travel guidance only. Prices, visa requirements, and timings change frequently — always verify details with official sources before booking travel.

## License

See [LICENSE](LICENSE) for details.
