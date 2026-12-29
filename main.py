
import requests
import json
from pydantic import BaseModel, ConfigDict, ValidationError


# STEP 1: Define the JSON schema
class ElectronicsTopic(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    topic: str
    definition: str
    working: str
    applications: list[str]


# STEP 2: Generate and validate data
def generate_data(topic):

    url = "http://localhost:11434/api/generate"

    prompt = f"""
    Explain the electronics topic: {topic}.

    Return ONLY a JSON object with these fields:
    topic: string
    definition: string
    working: string
    applications: list of strings

    Do not include markdown or extra text.
    """

    # Allow maximum 3 attempts
    for attempt in range(3):

        try:
            response = requests.post(
                url,
                json={
                    "model": "qwen2.5:1.5b",
                    "prompt": prompt,
                    "format": "json",
                    "stream": False
                },
                timeout=120
            )

            response.raise_for_status()

            result = response.json()
            ai_output = result["response"]

            # Convert JSON into Python data
            data = json.loads(ai_output)

            # Validate against schema
            validated_data = ElectronicsTopic.model_validate(data)

            print(f"Successful on attempt {attempt + 1}")

            return validated_data.model_dump()

        except (json.JSONDecodeError, ValidationError) as error:

            print(f"Attempt {attempt + 1} failed.")

            # Prepare repair prompt for next attempt
            prompt = f"""
            Your previous response was invalid.

            Error: {error}

            Previous response:
            {ai_output if 'ai_output' in locals() else 'Invalid JSON'}

            Generate corrected JSON for the topic: {topic}.

            Required fields:
            topic: string
            definition: string
            working: string
            applications: list of strings

            Return ONLY valid JSON.
            """

    raise ValueError("Failed after 3 attempts. Could not generate valid data.")


# STEP 3: Run the program
if __name__ == "__main__":

    topic = input("Enter an electronics topic: ")

    try:
        output = generate_data(topic)

        print("\nValidated JSON Output:")
        print(json.dumps(output, indent=4))

    except (ValueError, requests.RequestException) as error:
        print("Error:", error)
        print("\nTesting invalid data:")

try:
    ElectronicsTopic.model_validate({
        "topic": "Diode",
        "definition": "A semiconductor device",
        "working": "Allows current in one direction",
        "applications": "Rectification"
    })

except ValidationError as error:
    print("Invalid data rejected successfully!")
