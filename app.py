import chainlit as cl
from src.llm import imageanlyzed_and_askquestion
from src.welcome import get_welcome_message
import base64
import asyncio
from src.prompt import system_instruction  # Keeps system instruction (languages) consistent

with open("chainlit.md", "r", encoding="utf-8") as file:
    chainlit_md_content = file.read()

@cl.on_chat_start
async def on_chat_start():
    """Initialize chat session and ensure system instruction is included"""
    cl.user_session.set("chat_history", [{"role": "system", "content": system_instruction}])  # Keep system instruction
    await cl.Message(content=get_welcome_message()).send()

@cl.on_message
async def main(message: cl.Message):
    """Handles user messages asynchronously, ensuring images & texts are properly linked per session"""

    messages = cl.user_session.get("chat_history", [{"role": "system", "content": system_instruction}])

    base64_image_url = None
    text = message.content if message.content else ""

    # Process images if present
    if message.elements:
        images = [file for file in message.elements if "image" in file.mime]
        
        if images:
            image_url = images[0].path  # Get image path
            try:
                with open(image_url, "rb") as image_file:
                    image_data = image_file.read()
                    base64_image_url = f"data:image/png;base64,{base64.b64encode(image_data).decode('utf-8')}"
            except Exception as e:
                await cl.Message(content=f"Error processing image: {str(e)}").send()
                return

    # Process request asynchronously while ensuring it is session-bound
    try:
        combined_message = await imageanlyzed_and_askquestion(base64_image_url, text, cl.user_session)
        await cl.Message(content=combined_message).send()
    except Exception as e:
        await cl.Message(content=f"Error processing request: {str(e)}").send()

    messages.append({"role": "user", "content": text})  # Store user input in session
    cl.user_session.set("chat_history", messages)  # Save updated history
