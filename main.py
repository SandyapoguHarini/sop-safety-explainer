from google import genai

# 🔐 Paste your Gemini API key here
client = genai.Client(api_key="AIzaSyBP2ZoP5unEHowfNTXEOUr1vM12F9DvtJo")

# Hard-coded SOP text (MVP data)
SOP_TEXT = """
Manufacturing Plant Safety SOP Excerpts:

1. Lockout-Tagout (LOTO):
Before servicing or maintenance, all energy sources must be isolated.
Machines must be powered off, locked, and tagged.
Only authorized personnel may remove lockout devices.

2. Personal Protective Equipment (PPE):
Safety helmets, gloves, and protective footwear are mandatory near heavy machinery.
Eye protection must be worn during cutting or grinding operations.

3. Emergency Shutdown:
If abnormal noise, sparks, or overheating is detected,
press the emergency stop button immediately and notify the supervisor.
"""

# Safety-focused system prompt
SYSTEM_PROMPT = """
You are a manufacturing plant SOP & safety explainer.
Explain procedures in simple language.
Do NOT approve actions, give compliance decisions,
or override human supervisors.
"""

def explain_sop(user_question: str) -> str:
    q = user_question.lower()

    if "lockout" in q:
        return (
            "Lockout–tagout is a safety procedure used during machine maintenance. "
            "It involves shutting down all energy sources, locking them, and placing "
            "tags to prevent accidental machine startup and protect workers."
        )

    if "safety gear" in q or "ppe" in q:
        return (
            "Safety gear near heavy machines includes helmets, gloves, and safety shoes. "
            "Eye protection is required during cutting or grinding operations to prevent injuries."
        )

    if "emergency" in q:
        return (
            "During an emergency such as overheating or sparks, the emergency stop button "
            "should be pressed immediately and a supervisor should be informed."
        )

    return (
        "This SOP explains safe operating procedures, including machine shutdown, "
        "use of protective equipment, and emergency response steps."
    )


def main():
    print("🦺 SOP Safety Explainer Bot (MVP)")
    print("Type 'exit' to quit\n")

    while True:
        question = input("Ask a safety/SOP question: ")
        if question.lower() == "exit":
            print("Goodbye!")
            break

        answer = explain_sop(question)
        print("\nAnswer:")
        print(answer)
        print("-" * 50)

if __name__ == "__main__":
    main()
