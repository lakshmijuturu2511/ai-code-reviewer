def get_ai_suggestions(code):
    try:
        from openai import OpenAI
        client = OpenAI(api_key="YOUR_API_KEY")

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "user", "content": f"Review this code and suggest improvements:\n{code}"}
            ]
        )

        return response.choices[0].message.content

    except Exception:
        return "AI suggestions not available (API key missing or error)"