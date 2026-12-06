"""Summarize meeting notes: python summarize.py notes.txt"""

import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()  # reads OPENAI_API_KEY and OPENAI_BASE_URL


def summarize(text: str) -> str:
    r = client.chat.completions.create(
        model=os.environ.get("MODEL", "gpt-5.4-mini"),
        messages=[
            {"role": "system", "content": "Summarize these meeting notes as action items with owners."},
            {"role": "user", "content": text[: int(os.environ.get("MAX_CHARS", 12000))]},
        ],
    )
    return r.choices[0].message.content


if __name__ == "__main__":
    print(summarize(open(sys.argv[1]).read()))
