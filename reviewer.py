import sys
from pathlib import Path
from ollama import chat

MODEL_NAME = "qwen2.5-coder:1.5b"
OUTPUT_FILE = "review_output.md"

SYSTEM_PROMPT = """
You are a senior embedded C software reviewer.

Review the provided C code and detect only real issues that are explicitly present in the code.

STRICT RULES:
1. Return ONLY the required Markdown format.
2. Do NOT add introductions.
3. Do NOT add conclusions.
4. Do NOT use placeholders like function_name() or issue description.
5. Do NOT invent issues.
6. Use ONLY these tags: [CRITICAL], [BUG], [WARNING], [STYLE].
7. Do NOT use subheadings like #### CRITICAL.
8. The response must contain exactly these two sections:
   ## Issues Detected
   ## Fixed Code

Focus especially on:
- buffer overflow
- missing bounds checks
- out-of-bounds reads
- unsafe strcpy usage
- missing required headers
- integer division
- invalid loop conditions
- unsafe global variable names
- missing #include <string.h> when using strcpy(), strlen(), or strncpy()
- global variable named index as a [STYLE] issue

In the fixed code, make sure to:
- add #include <string.h> if string functions are used
- replace unsafe strcpy() with strncpy()
- after strncpy(), explicitly add:
  local[sizeof(local) - 1] = '\0';
- cast sum to float in compute_average()
- rename the global variable index to buffer_index
- add bounds checking before every buffer access
- preserve the original program behavior while fixing the bugs
- ensure the corrected code compiles without warnings

Required output format:

## Issues Detected

1. [CRITICAL] write_buffer() - no bounds check before writing to buffer
2. [BUG] compute_average() - loop condition i <= size causes out-of-bounds read
3. [BUG] compute_average() - integer division truncates the float result
4. [WARNING] process_message() - strcpy() is unsafe and can cause buffer overflow
5. [WARNING] process_message() - missing #include <string.h> for string functions
6. [STYLE] global variable index - name may conflict with reserved/POSIX names

## Fixed Code

Provide the full corrected C code only.
The fixed code must include #include <string.h> and must rename the global variable index to buffer_index everywhere.
When using strncpy(), ensure the destination buffer is null-terminated.
"""


def read_c_file(file_path: str) -> str:
    path = Path(file_path)

    if not path.exists():
        print(f"Error: file not found: {file_path}")
        sys.exit(1)

    if path.suffix != ".c":
        print("Error: the input file must be a .c file")
        sys.exit(1)


    try:
        return path.read_text(encoding="utf-8")
    except Exception as error:
        print(f"Error: unable to read file: {error}")
        sys.exit(1)


def review_code(code_c: str) -> str:
    try:
        response = chat(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": code_c},
            ],
            options={
                "temperature": 0,
                "top_p": 0.1,
                "seed": 42
            }
        )

        return response["message"]["content"]

    except Exception as error:
        print(f"Error: unable to contact Ollama model: {error}")
        sys.exit(1)


def validate_response(review: str) -> str:
    if "## Issues Detected" not in review or "## Fixed Code" not in review:
        return (
            "## Issues Detected\n\n"
            "1. [WARNING] reviewer.py - LLM response did not match the required format.\n\n"
            "## Fixed Code\n\n"
            "/* No fixed code generated because the model response was malformed. */\n"
        )

    return review


def save_review(review: str) -> None:
    try:
        Path(OUTPUT_FILE).write_text(review, encoding="utf-8")
    except Exception as error:
        print(f"Error: unable to write output file: {error}")
        sys.exit(1)


def print_summary(review: str) -> None:
    issue_count = (
        review.count("[CRITICAL]")
        + review.count("[BUG]")
        + review.count("[WARNING]")
        + review.count("[STYLE]")
    )

    print("Review completed successfully.")
    print(f"Issues detected: {issue_count}")
    print(f"Output saved to {OUTPUT_FILE}")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python reviewer.py path/to/file.c")
        sys.exit(1)

    file_path = sys.argv[1]

    code_c = read_c_file(file_path)
    review = review_code(code_c)
    review = validate_response(review)
    save_review(review)
    print_summary(review)


if __name__ == "__main__":
    main()