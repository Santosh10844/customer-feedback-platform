from app.services.ai_service import analyze_feedback

feedback = "I paid for my order, but it has not been delivered even after 10 days."

result = analyze_feedback(feedback)

print(result)