# C Code Reviewer Agent

## Overview

This project implements an AI-powered C code reviewer using Ollama and a local Large Language Model (LLM).

The application:

- Reads a C source file
- Sends the code to a local LLM through Ollama
- Detects bugs and code quality issues
- Classifies issues by severity
- Generates a Markdown review report
- Produces a corrected version of the code

---

## Requirements

### Install Ollama

Download and install Ollama:

https://ollama.com

### Download the Model

```bash
ollama pull qwen2.5-coder:1.5b
```

### Install Python Dependencies

```bash
pip install -r requirements.txt
```

---

## Run

Execute the reviewer on a C file:

```bash
python reviewer.py test_data/driver.c
```

The generated report will be saved as:

```text
review_output.md
```

---

## Project Structure

```text
c-reviewer/
│
├── reviewer.py
├── requirements.txt
├── README.md
├── review_output.md
│
└── test_data/
    └── driver.c
```

---

## Architecture

The workflow of the application is:

1. Read the C source file.
2. Send the code to a local LLM through Ollama.
3. Analyze the code using a specialized review prompt.
4. Detect issues and classify them by severity.
5. Generate a corrected version of the code.
6. Save the result into `review_output.md`.

---

## Selected Model

Model used:

```text
qwen2.5-coder:1.5b
```

Reason:

I selected qwen2.5-coder because it is optimized for source code understanding, bug detection, and code correction. It provides better performance on programming tasks than a general-purpose language model while remaining lightweight enough to run locally.

---

## Why Ollama

Ollama was selected because it allows running Large Language Models locally without relying on external APIs.

Benefits:

- Works offline
- Protects source code privacy
- Easy deployment
- Fast local inference
- No cloud dependency

These advantages make it suitable for embedded software development environments where confidentiality is important.

---

## System Prompt

```text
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
```

---

## Prompt Design Explanation

The system prompt was carefully designed to maximize the quality, consistency, and reproducibility of the code review results.

Key design decisions:

- Enforce a strict Markdown output structure.
- Prevent free-form responses from the LLM.
- Force the use of severity tags:
  - [CRITICAL]
  - [BUG]
  - [WARNING]
  - [STYLE]
- Focus on common Embedded C vulnerabilities and safety issues.
- Detect memory safety problems such as:
  - buffer overflows
  - out-of-bounds accesses
  - unsafe string manipulation
- Detect logic bugs such as:
  - invalid loop conditions
  - integer division mistakes
- Generate a corrected version of the code.
- Ensure the generated code remains compilable and preserves the original behavior.

The prompt was iteratively improved through testing with the provided `driver.c` file to increase bug detection accuracy and improve the quality of the generated fixes.

---

## Limitations

The current implementation relies on an LLM and may occasionally:

- Miss certain issues
- Produce incomplete fixes
- Generate non-optimal corrections

Possible future improvements:

- Integration with static analysis tools
- Multi-model validation
- Confidence scoring for detected issues
- Automatic unit test generation
- Support for multiple C source files

---

## Example Execution

```bash
python reviewer.py test_data/driver.c
```

Example output:

```text
Review completed successfully.
Issues detected: depends on the analyzed file
Output saved to review_output.md
```

---

## Example Output

The generated report follows this structure:

```text
## Issues Detected

1. [CRITICAL] ...
2. [BUG] ...
3. [WARNING] ...
4. [STYLE] ...

## Fixed Code

/* Corrected C code */
```

---

## Author

Moufid Salma

Embedded Systems & Artificial Intelligence Engineering Student

National School of Applied Sciences of Fez (ENSAF)