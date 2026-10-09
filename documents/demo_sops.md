# Demo logistics SOPs

## Incomplete address
When delivery fails because of an incomplete address, support must contact the customer to confirm the complete address, including the house number, street, locality and postal code. After confirmation, request a delivery reattempt from the carrier. Do not promise a delivery date until the carrier confirms it.

## No tracking updates
If a shipment has no new tracking events for more than 48 hours, support should open a carrier investigation. Include the shipment ID, last tracking event and its timestamp. Inform the customer that an investigation is pending. Do not mark the shipment as lost without confirmation from the carrier.

## Delivered but not received
If tracking says delivered but the customer reports non-receipt, verify the delivery address and ask whether a household member or reception accepted the parcel. Request proof of delivery from the carrier. Escalate discrepancies to the support lead. Do not automatically issue a refund.

## Return requested
For a return request, first verify the order's eligibility against the merchant's return policy. Record the reason for the return and check whether the customer prefers an exchange. Initiate reverse pickup only after eligibility is confirmed. This demo does not define a universal return window or refund amount.

## Carrier API outage
If a carrier API returns repeated server errors, record the carrier name, endpoint, HTTP status and incident start time. Retry failed requests with exponential backoff, using at most three retries. Escalate to engineering if failures continue. Never log API keys or customer credentials.

## Demo scope
These documents are synthetic portfolio examples. OpsSearch explains documented procedures. It cannot contact customers, update shipments, issue refunds or execute carrier operations. Shipment-specific statuses and delivery dates are not available in this knowledge base.