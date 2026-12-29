
# Task 02 - Structured Output

## Project Description

This project uses a locally running AI model through Ollama
to generate structured JSON information about electronics topics.

## Technologies Used

- Python
- Ollama
- Qwen 2.5 (1.5B)
- Pydantic
- Requests

## Features

1. Defines a JSON schema using Pydantic.
2. Generates JSON output using an AI model.
3. Validates the output against the schema.
4. Rejects invalid JSON and incorrect data types.
5. Retries generation up to three times when validation fails.

## Installation

Install the required libraries:

    python -m pip install requests pydantic

Install Ollama and download the model:

    ollama pull qwen2.5:1.5b

## Run the Project

    python main.py

## Example Input

    PN Junction Diode

## Expected Output

The program returns validated JSON containing:

- Topic
- Definition
- Working principle
- Applications

## Author

Created as part of Task 02 - Structured Output.
