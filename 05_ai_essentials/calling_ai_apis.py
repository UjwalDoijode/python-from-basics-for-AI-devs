# ============================================================
# calling_ai_apis.py
# ------------------------------------------------------------
# This file demonstrates how to call real AI APIs:
#   - Anthropic Claude (claude-3-sonnet, claude-3-haiku, etc.)
#   - OpenAI GPT (gpt-4, gpt-3.5-turbo, etc.)
# Both SDKs follow similar patterns.
#
# SETUP: Create a .env file with:
#   ANTHROPIC_API_KEY=sk-ant-your-key-here
#   OPENAI_API_KEY=sk-your-openai-key-here
# ============================================================

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


# ============================================================
# ANTHROPIC CLAUDE
# ============================================================

# pip install anthropic
import anthropic


def simple_claude_call():
    """
    The simplest possible Claude API call.
    This is the "Hello World" of AI APIs.
    """
    # The client reads ANTHROPIC_API_KEY from environment automatically
    client = anthropic.Anthropic()

    # Create a message — this sends the API request and waits for the full response
    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",   # Model to use
        max_tokens=200,                        # Maximum tokens in the response
        messages=[
            {"role": "user", "content": "What is Python, in one sentence?"}
        ]
    )

    # The response content is a list of blocks — usually just one text block
    return message.content[0].text


def claude_with_system_prompt(user_question: str) -> str:
    """
    Use a system prompt to give Claude a persona or set behavior.
    System prompts are how you customize the AI's behavior for your use case.
    """
    client = anthropic.Anthropic()

    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=500,
        # System prompt sets the AI's behavior and persona
        system="You are a Python tutor. Explain concepts clearly and concisely, "
               "always include a short code example.",
        messages=[
            {"role": "user", "content": user_question}
        ]
    )

    return message.content[0].text


def claude_multi_turn_chat(conversation_history: list, new_message: str) -> tuple[str, list]:
    """
    Multi-turn conversation — maintain history across multiple messages.
    You must send the FULL conversation history with every API call
    because the API is stateless (no memory between calls).

    Returns: (assistant_response, updated_history)
    """
    client = anthropic.Anthropic()

    # Add the new user message to history
    conversation_history.append({"role": "user", "content": new_message})

    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=500,
        system="You are a helpful Python programming assistant.",
        messages=conversation_history   # Send the full history each time
    )

    response_text = message.content[0].text

    # Add Claude's response to history for the next turn
    conversation_history.append({"role": "assistant", "content": response_text})

    return response_text, conversation_history


def claude_streaming(prompt: str):
    """
    Stream responses token by token — shows text as it's generated.
    This is how ChatGPT and Claude.ai show responses character by character.
    Better UX for long responses — user sees output immediately.
    """
    client = anthropic.Anthropic()

    print("Streaming response: ", end="", flush=True)

    # 'with client.messages.stream(...)' opens a streaming connection
    with client.messages.stream(
        model="claude-3-5-sonnet-20241022",
        max_tokens=200,
        messages=[{"role": "user", "content": prompt}]
    ) as stream:
        # text_stream yields each text chunk as it arrives
        for text_chunk in stream.text_stream:
            print(text_chunk, end="", flush=True)   # flush=True prints immediately

    print()  # New line after streaming completes


def claude_with_usage_tracking(prompt: str) -> dict:
    """
    Track token usage — important for monitoring costs in production.
    Anthropic charges per input + output token.
    """
    client = anthropic.Anthropic()

    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=200,
        messages=[{"role": "user", "content": prompt}]
    )

    return {
        "response": message.content[0].text,
        "input_tokens": message.usage.input_tokens,
        "output_tokens": message.usage.output_tokens,
        "model": message.model,
        "stop_reason": message.stop_reason   # "end_turn", "max_tokens", etc.
    }


# ============================================================
# OPENAI GPT (same pattern, different SDK)
# ============================================================

# pip install openai
from openai import OpenAI


def simple_gpt_call(prompt: str) -> str:
    """
    OpenAI's API is structurally very similar to Anthropic's.
    Main difference: 'system' is a message with role='system',
    not a separate parameter.
    """
    client = OpenAI()   # Reads OPENAI_API_KEY automatically

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        max_tokens=200,
        messages=[
            # OpenAI uses a 'system' role message instead of a separate parameter
            {"role": "system", "content": "You are a concise Python tutor."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


# ============================================================
# MAIN — Run the examples
# ============================================================

if __name__ == "__main__":
    anthropic_key = os.getenv("ANTHROPIC_API_KEY")
    openai_key = os.getenv("OPENAI_API_KEY")

    if not anthropic_key or anthropic_key == "not-set":
        print("⚠️  ANTHROPIC_API_KEY not found in .env — skipping Anthropic examples")
        print("   Add it to your .env file: ANTHROPIC_API_KEY=sk-ant-...")
    else:
        print("=" * 60)
        print("1. Simple Claude call")
        print("=" * 60)
        response = simple_claude_call()
        print(f"Response: {response}\n")

        print("=" * 60)
        print("2. Claude with system prompt")
        print("=" * 60)
        response = claude_with_system_prompt("What is a list comprehension?")
        print(f"Response:\n{response}\n")

        print("=" * 60)
        print("3. Multi-turn conversation")
        print("=" * 60)
        history = []
        response1, history = claude_multi_turn_chat(history, "What is a decorator in Python?")
        print(f"Turn 1: {response1[:200]}...\n")
        response2, history = claude_multi_turn_chat(history, "Can you show me a real example?")
        print(f"Turn 2: {response2[:200]}...\n")

        print("=" * 60)
        print("4. Streaming response")
        print("=" * 60)
        claude_streaming("Explain Python's GIL in 2 sentences.")

        print("\n" + "=" * 60)
        print("5. Usage tracking")
        print("=" * 60)
        result = claude_with_usage_tracking("What is recursion?")
        print(f"Input tokens: {result['input_tokens']}")
        print(f"Output tokens: {result['output_tokens']}")
        print(f"Stop reason: {result['stop_reason']}")

    if not openai_key:
        print("\n⚠️  OPENAI_API_KEY not found — skipping OpenAI example")
    else:
        print("\n" + "=" * 60)
        print("6. OpenAI GPT call")
        print("=" * 60)
        gpt_response = simple_gpt_call("What is a Python generator?")
        print(f"GPT response: {gpt_response}")
