
"""
Independent validation cases for capability-aware retrieval.

Keep these separate from the original 24 development cases.
"""

CASES = [
    {
        "question": "Does this tool have permission to issue refunds?",
        "heading": "Demo scope",
    },
    {
        "question": "Can OpsSearch change a customer's shipment status?",
        "heading": "Demo scope",
    },
    {
        "question": "What actions is the assistant unable to execute?",
        "heading": "Demo scope",
    },
    {
        "question": "Can the system contact customers on its own?",
        "heading": "Demo scope",
    },
    {
        "question": "Can support request another delivery attempt after confirming an address?",
        "heading": "Incomplete address",
    },
    {
        "question": "Can the carrier retry failed API requests three times?",
        "heading": "Carrier API outage",
    },
    {
        "question": "Does support need proof of delivery when a parcel is missing?",
        "heading": "Delivered but not received",
    },
    {
        "question": "What information is required to investigate missing tracking events?",
        "heading": "No tracking updates",
    },
]
