from smolagents import tool
import ollama


@tool
def ask_qwen(prompt: str) -> str:
    """
    Ask the local Qwen model to answer a prompt.

    Args:
        prompt: The question or task that Qwen should handle.

    Returns:
        Qwen's response as text.
    """
    response = ollama.chat(
        model="qwen2.5:1.5b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"]