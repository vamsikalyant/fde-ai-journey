from enum import Enum
from pydantic import BaseModel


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


# Simulate what an LLM might return, as a Python dict
data = {
    "customer_name": "Priya Sharma",
    "company": "Acme Retail",
    "issue_type": "payment",
    "priority": "urgent",
    "amount": 42500,
    "currency": "INR",
    "summary": "Payment failed and order is stuck",
}

ticket = Ticket(**data)
print(ticket)
print("Amount type:", type(ticket.amount))