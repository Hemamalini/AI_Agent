import requests
from smolagents import CodeAgent, LiteLLMModel, tool
 
# 1. MODEL CONFIGURATION
# ----------------------------------
model = LiteLLMModel(
    model_id="ollama_chat/gemma4:e2b",
    api_base="http://127.0.0.1:11434",
     num_ctx=8192,
)
#----------------------------
# 2. CREATE TRANSLATION TOOL
@tool
def translate_text(text: str, target_language: str) -> str:
    """
    Translate text into the requested target language.

    Args:
        text: Text that needs translation.
        target_language: Target language code, such as fr, en, or de.
    """

    response = requests.post(
        "https://libretranslate.com/translate",
        json={
            "q": text,
            "source": "auto",
            "target": target_language,
            "format": "text"
        },
        timeout=30
    )

    response.raise_for_status()

    result = response.json()

    return result["translatedText"]

# ----------------------------------
# 3. CREATE AI AGENT
# ----------------------------------
agentTranslate = CodeAgent(  
    tools=[translate_text],
    model=model,
    instructions="""
    You are Alfred, an intelligent AI Translation Agent.
    Your workflow:
    1. THOUGHT:
       Understand the user's question.
    2. ACTION:
       If the user asks to translate text,
       call the translate_text tool.
    3. OBSERVATION:
       Analyze the translated text returned
       by the tool.
    4. UPDATED THOUGHT:
       Decide whether you have enough
       information to answer.
    5. FINAL ANSWER:
       Give a clear and accurate response.
    Rules:
    - Never invent translation information.
    - Always use the translation tool for translations.
    - If the tool fails, explain the error.
    - Keep answers simple and understandable.
    """,
    max_steps=5,
    verbosity_level=2,
)

# ----------------------------------
# 4. RUN AGENT
# ----------------------------------

# ----------------------------------
# 4. RUN AGENT
# ----------------------------------

user_input = input("Enter text to translate: ")
target_language = input("Enter target language code (e.g., fr, en, de): ")

# Run translation agent
translated_text = agentTranslate.run(
    f"Translate the following text into {target_language}. "
    f"Return ONLY the translated text: {user_input}"
)

# Display clean output
print("\n" + "=" * 45)
print("         ALFRED - TRANSLATION")
print("=" * 45)

print(f"\nINPUT:")
print(user_input)

print(f"\nTRANSLATE TO:")
print(target_language)

print(f"\nFINAL:")
print(translated_text)

print("\n" + "=" * 45)

