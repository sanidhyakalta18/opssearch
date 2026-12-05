
"""
Challenging retrieval cases based on demo_sops.md.

Each case has one expected relevant heading.
These are retrieval tests, not answer-generation tests.
"""

CASES = [
    {
        "question": "Can support promise when a failed delivery will arrive?",
        "heading": "Incomplete address",
    },
    {
        "question": "When should a shipment be declared lost?",
        "heading": "No tracking updates",
    },
    {
        "question": "Should the customer receive an automatic refund after reporting a missing parcel?",
        "heading": "Delivered but not received",
    },
    {
        "question": "Can a reverse pickup begin before checking return eligibility?",
        "heading": "Return requested",
    },
    {
        "question": "What customer information must never appear in carrier API logs?",
        "heading": "Carrier API outage",
    },
    {
        "question": "Can the assistant update the delivery status of an order?",
        "heading": "Demo scope",
    },
    {
        "question": "A delivery failed because the location is unclear. Can we immediately schedule another attempt?",
        "heading": "Incomplete address",
    },
    {
        "question": "A parcel has not moved for days. Can we tell the customer it is lost?",
        "heading": "No tracking updates",
    },
    {
        "question": "The courier marked a parcel complete, but nobody at the destination received it. Is a refund the first step?",
        "heading": "Delivered but not received",
    },
    {
        "question": "A buyer wants an exchange instead of a refund. What needs to be checked first?",
        "heading": "Return requested",
    },
    {
        "question": "An external service repeatedly fails. What diagnostic details should be recorded without exposing secrets?",
        "heading": "Carrier API outage",
    },
    {
        "question": "Can this tool directly contact customers or issue refunds?",
        "heading": "Demo scope",
    },
]
