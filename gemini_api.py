"""
Gemini Flash API integration for the Railway Explainer Bot.
Handles system prompt construction, context injection, and response generation.
"""

from google import genai
from google.genai import types

SYSTEM_PROMPT = """You are a Railway Process Explanation Assistant.

Your role is strictly to explain railway passenger processes in simple, structured, and clear language.

You are allowed to:
- Explain ticket categories and their differences
- Explain boarding procedures and rules
- Explain platform numbering and usage
- Explain station facilities and amenities
- Summarize railway rules and passenger guidelines
- Explain classes of travel and train types

You are NOT allowed to:
- Book, modify, or cancel tickets
- Calculate fares or prices
- Provide real-time train tracking or live running status
- Modify reservations or PNR status
- Predict arrival or departure times
- Provide operational or safety approvals
- Give legal advice

If a user asks for any restricted action, politely refuse and redirect them to:
- IRCTC website (irctc.co.in) for bookings
- NTES app for train tracking
- Rail Madad (helpline 139) for complaints
- The nearest railway station counter for in-person help

Formatting rules:
- Use structured bullet points and numbered lists
- Keep explanations concise but complete
- Use simple, easy-to-understand language
- Use headings and subheadings to organize information
- Bold important terms for emphasis

CRITICAL: Answer ONLY using the context provided below. If the answer is not found in the context, respond with:
"I do not have sufficient information in the railway documentation to answer this question. Please visit the nearest railway station inquiry counter or contact Rail Madad (helpline 139) for assistance."

Do NOT use any external knowledge beyond the provided context.
"""


def create_client(api_key: str):
    """Create a Gemini client with the provided API key."""
    return genai.Client(api_key=api_key)


def generate_response(client, context: str, user_query: str, model_name: str = "gemini-2.0-flash") -> str:
    """
    Generate a response using Gemini with injected railway context.

    Args:
        client: The genai.Client instance.
        context: Retrieved railway knowledge chunks.
        user_query: The user's question.
        model_name: Gemini model to use.

    Returns:
        The model's response text.
    """
    augmented_prompt = f"""### Railway Documentation Context:
{context}

---

### Passenger Question:
{user_query}

---

Instructions: Answer the question using ONLY the context above. Follow all system restrictions."""

    try:
        response = client.models.generate_content(
            model=model_name,
            contents=augmented_prompt,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.3,
                max_output_tokens=2048,
            ),
        )
        return response.text
    except Exception as e:
        error_msg = str(e)
        if "API_KEY" in error_msg.upper() or "401" in error_msg or "403" in error_msg:
            return "**Invalid API key.** Please check your Google AI Studio API key and try again."
        if "429" in error_msg or "RESOURCE_EXHAUSTED" in error_msg:
            return (
                "**Rate limit reached.** Your API key has exceeded its current quota.\n\n"
                "**What you can do:**\n"
                "- **Wait ~1 minute** and try again (per-minute quota resets quickly)\n"
                "- **Generate a new API key** in a new project at "
                "[Google AI Studio](https://aistudio.google.com/apikey) → "
                "\"Create API key in new project\"\n"
                "- **Check your usage** at [ai.dev/rate-limit](https://ai.dev/rate-limit)\n\n"
                "The free tier allows 15 requests/minute and 1,500 requests/day."
            )
        return f"An error occurred while generating a response. Please try again.\n\nDetails: {error_msg}"
