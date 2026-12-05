
"""
Additional retrieval evaluation cases.

Each expected heading must be verified against
the actual documents before using these cases
to report evaluation metrics.
"""

CASES = [
    {
        "question": (
            "The courier says the package arrived, "
            "but the recipient insists nothing was received. "
            "What should we check?"
        ),
        "heading": "Delivered but not received",
    },
    {
        "question": (
            "The tracking page hasn't changed in two days. "
            "What should the operations team investigate?"
        ),
        "heading": "No tracking updates",
    },
    {
        "question": (
            "The destination details are missing information. "
            "How should support handle the shipment?"
        ),
        "heading": "Incomplete address",
    },
    {
        "question": (
            "Our shipping provider's integration is failing "
            "repeatedly. How should the team recover?"
        ),
        "heading": "Carrier API outage",
    },
    {
        "question": (
            "A customer says their order is missing even though "
            "the delivery system marks it complete."
        ),
        "heading": "Delivered but not received",
    },
    {
        "question": (
            "The carrier endpoint is unavailable. "
            "What retry and escalation process applies?"
        ),
        "heading": "Carrier API outage",
    },
    {
        "question": (
            "A parcel cannot be delivered because the "
            "customer's location details are insufficient."
        ),
        "heading": "Incomplete address",
    },
    {
        "question": (
            "A shipment appears stuck in transit with no "
            "new events. What happens next?"
        ),
        "heading": "No tracking updates",
    },
]
