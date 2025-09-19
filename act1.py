import openai

def get_ai_response(prompt, model="gpt-3.5-turbo", max_tokens=256, temperature=0.7, api_key=None):
    """
    Generates a response from an AI model given a prompt.

    Args:
        prompt (str): The input text to send to the AI.
        model (str): The model name to use.
        max_tokens (int): Maximum number of tokens in the response.
        temperature (float): Sampling temperature.
        api_key (str): OpenAI API key.

    Returns:
        str: The AI-generated response.
    """
    if api_key is None:
        raise ValueError("API key must be provided.")

    openai.api_key = api_key

    try:
        response = openai.ChatCompletion.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_tokens,
            temperature=temperature
        )
        ai_message = response.choices[0].message['content'].strip()
        return ai_message
    except Exception as e:
        print(f"Error generating AI response: {e}")
        return ""

# Example usage:
if __name__ == "__main__":
    prompt = "Explain the theory of relativity in simple terms."
    api_key = "your-openai-api-key"
    response = get_ai_response(prompt, api_key=api_key)
    print("AI Response:", response)