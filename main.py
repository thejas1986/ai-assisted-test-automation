import os

from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

api_key = os.getenv(
    "OPENAI_API_KEY"
)

if not api_key:
    raise ValueError(
        "OPENAI_API_KEY not found in environment variables."
    )

client = OpenAI(
    api_key=api_key
)


def generate_automation_script(
    scenario: str
) -> str:
    """
    Generate Selenium Python automation script.
    """

    prompt = f"""
Generate a Selenium Python automation script for the following test scenario.

Test Scenario:
{scenario}

Requirements:
- Use Selenium WebDriver
- Use Python
- Include assertions
- Include browser cleanup
- Return only valid Python code
- Do not include explanations
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3
        )

        return response.choices[0].message.content or ""

    except Exception as e:
        print(
            f"Error generating script: {e}"
        )
        return ""


def save_script(
    script: str,
    file_name: str = "generated_script.py"
) -> None:
    """
    Save generated automation script.
    """

    with open(
        file_name,
        "w",
        encoding="utf-8"
    ) as file:
        file.write(script)


def main():
    scenario = input(
        "Test Scenario: "
    ).strip()

    if not scenario:
        print(
            "Scenario cannot be empty."
        )
        return

    script = generate_automation_script(
        scenario
    )

    if not script:
        return

    print(script)

    save_script(script)

    print(
        "\nScript saved to generated_script.py"
    )


if __name__ == "__main__":
    main()