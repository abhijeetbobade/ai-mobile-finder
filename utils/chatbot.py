import ollama

def get_ai_response(user_query, mobile_details):

    prompt = f"""
    You are an advanced AI smartphone expert.

    User Query:
    {user_query}

    Recommended Phones:
    {mobile_details}

    Explain:
    - which phone is best
    - gaming performance
    - camera quality
    - battery backup
    - display quality
    - charging speed
    - value for money
    - which user should buy it

    Give detailed AI analysis.
    """

    response = ollama.chat(
        model='phi3',
        messages=[
            {
                'role': 'user',
                'content': prompt
            }
        ]
    )

    return response['message']['content']