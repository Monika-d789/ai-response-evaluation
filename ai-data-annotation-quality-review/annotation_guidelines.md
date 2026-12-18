# Text Annotation Guidelines

## Task
Assign one intent label and one sentiment label to each sentence.

## Intent definitions
| Label | Use when |
|---|---|
| ORDER_STATUS | The person asks where an order is or whether it has been dispatched or delivered. |
| REFUND_REQUEST | The person asks for a refund, their money back, or how to obtain a refund. |
| GENERAL_ENQUIRY | The sentence is a general information question that does not match another label. |
| FEEDBACK | The sentence gives an opinion, thanks, praise, or criticism without making an order-status or refund request. |

## Sentiment definitions
| Label | Use when |
|---|---|
| POSITIVE | The sentence clearly expresses satisfaction or happiness. |
| NEUTRAL | The sentence is factual or has no clear positive or negative emotion. |
| NEGATIVE | The sentence clearly expresses dissatisfaction, frustration, or a problem. |

## Decision rules
- Assign exactly one label from each category.
- Base labels on the words in the sentence, not assumptions about the speaker.
- A question can be neutral even if it concerns a problem, unless negative emotion is clearly expressed.
- If a sentence could reasonably fit more than one intent, flag it for review and explain why.
- Use FEEDBACK for standalone praise or criticism; use ORDER_STATUS when the main purpose is asking about an order.
- Do not add personal or sensitive information.
