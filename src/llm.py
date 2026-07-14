from openai import OpenAI
import asyncio
from src.prompt import system_instruction  # Ensures system instruction stays consistent

client = OpenAI()

async def ask_docquestion(messages, model="gpt-4o", temperature=0):
    """Asynchronously queries the LLM with user messages."""
    try:
        completion = await asyncio.to_thread(client.chat.completions.create, 
            model=model,
            messages=messages,
            temperature=temperature
        )
        return completion.choices[0].message.content
    except Exception as e:
        return f"Error processing text question: {str(e)}"

async def analyze_image(base64_image_url, model="gpt-4o", temperature=0):
    """Asynchronously analyzes an image using the LLM."""
    try:
        completion = await asyncio.to_thread(client.chat.completions.create, 
            model=model,
            messages=[{"role": "user", "content": [
                {"type": "text", "text": "Analyze this image and provide a detailed description."}, 
                {"type": "image_url", "image_url": {"url": base64_image_url}}
            ]}],
            temperature=temperature
        )
        return completion.choices[0].message.content
    except Exception as e:
        return f"Error analyzing image: {str(e)}"

async def imageanlyzed_and_askquestion(base64_image_url, text, user_session, model="gpt-4o", temperature=0):
    """Handles both image analysis and text-based questioning asynchronously."""

    messages = user_session.get("chat_history", [{"role": "system", "content": system_instruction}])
    image_analysis_response = ""

    # Process image if present
    if base64_image_url:
        image_analysis_response = await analyze_image(base64_image_url, model, temperature)
        messages.append({"role": "assistant", "content": f"Image Analysis: {image_analysis_response}"})

    # Combine text question with image analysis if applicable
    user_query = f"{text}\n\n(Image Analysis: {image_analysis_response})" if image_analysis_response else text
    messages.append({"role": "user", "content": user_query})

    # Get final response
    final_answer = await ask_docquestion(messages, model, temperature)

    # Update session history
    user_session.set("chat_history", messages)

    return final_answer
