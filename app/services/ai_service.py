
import os
import json
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def analyze_feedback(feedback_text: str) -> dict:

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[
            {
                "role": "user",
                "parts": [
                    {
                        "text": f"""
                        You are a customer feedback analysis assistant.

                        Analyze this customer feedback:

                        {feedback_text}

                        Return:
                        1. sentiment: Positive, Negative, or Neutral.
                        2. category: Delivery, Product Quality, Payment,
                           Customer Support, or App & Technical Issues.
                        3. priority: Critical, High, or Normal.
                        4. issue_summary: A short summary of the issue.
                        5. suggested_response: A polite professional reply.
                        """
                    }
                ]
            }
        ],
        config={
            "response_mime_type": "application/json",
            "response_schema": {
                "type": "OBJECT",
                "properties": {
                    "sentiment": {
                        "type": "STRING",
                        "enum": ["Positive", "Negative", "Neutral"]
                    },
                    "category": {
                        "type": "STRING",
                        "enum": [
                            "Delivery",
                            "Product Quality",
                            "Payment",
                            "Customer Support",
                            "App & Technical Issues"
                        ]
                    },
                    "priority": {
                        "type": "STRING",
                        "enum": ["Critical", "High", "Normal"]
                    },
                    "issue_summary": {
                        "type": "STRING"
                    },
                    "suggested_response": {
                        "type": "STRING"
                    }
                },
                "required": [
                    "sentiment",
                    "category",
                    "priority",
                    "issue_summary",
                    "suggested_response"
                ]
            }
        }
    )

    result = json.loads(response.text)

    return result
