from enum import Enum
from pydantic import BaseModel, ValidationError
from dotenv import load_dotenv
from google import genai

class IssueType(str, Enum):
    PAYMENT = "payment"
    TECHNICAL = "technical"
    BILLING = "billing"
    OTHER = "other"


class Priority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Ticket(BaseModel):
    customer_name: str | None
    company: str | None
    issue_type: IssueType
    priority: Priority
    amount: float | None
    currency: str | None
    summary: str

load_dotenv()
client = genai.Client()

messages = [
    "Hi, I'm Priya Sharma from Acme Retail. Our payment of Rs 42,500 failed yesterday and the order is stuck. This is urgent, please fix today.",
    "This is Rohit. App keeps crashing on login since the update. No rush, just letting you know.",
    "Invoice #INV-2091 for $1,200 is overdue by two weeks. Contact: accounts@globex.example — please escalate.",
]

def extract_ticket(message: str, feedback: str = "") -> Ticket:
    prompt = f"""Extract structured ticket data from this customer message.

Rules:
- Use null for any field not stated in the message. Never invent values.
- priority: "high" if urgent/escalate/overdue, "low" if no rush, else "medium".
- currency: use the ISO code (INR, USD) only if an amount is stated.

Message: {message}"""
    if feedback:
        prompt += f"\n\nYour previous reply failed validation with this error:\n{feedback}\nReturn corrected JSON that follows the schema exactly."

    interaction = client.interactions.create(
        model="gemini-helium",
        input=prompt,
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": Ticket.model_json_schema(),
        },
    )
    return Ticket.model_validate_json(interaction.output_text)


for message in messages:
    try:
        ticket = extract_ticket(message)
    except ValidationError as error:
        print("Validation failed, retrying with feedback...")
        ticket = extract_ticket(message, feedback=str(error))
    print(ticket.model_dump_json(indent=2))
    print("---")