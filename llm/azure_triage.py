from openai import AzureOpenAI
from config.settings import *
from config.prompts import *

client = AzureOpenAI(
    api_key=AZURE_OPENAI_KEY,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_version=AZURE_OPENAI_API_VERSION
)

def llm_triage(feedback: str) -> dict:
    response = client.chat.completions.create(
        model=AZURE_OPENAI_DEPLOYMENT,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": USER_PROMPT.format(feedback=feedback)
            }
        ],
        temperature=0
    )

    return eval(response.choices[0].message.content)
