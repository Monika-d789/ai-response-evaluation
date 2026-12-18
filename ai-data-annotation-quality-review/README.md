# AI Data Annotation and Quality Review

## Project overview
This practice project demonstrates text classification, consistent labelling, and annotation quality review using fictional example sentences.

## Objective
Assign each sentence one intent label and one sentiment label, then check whether the labels follow the written guidelines.

## Label set
### Intent
- `ORDER_STATUS`: asks about the progress or location of an order.
- `REFUND_REQUEST`: asks for money to be returned or asks how to obtain a refund.
- `GENERAL_ENQUIRY`: asks a general information question that does not fit another label.
- `FEEDBACK`: gives feedback or an opinion without making an order-status or refund request.

### Sentiment
- `POSITIVE`: expresses satisfaction or a positive feeling.
- `NEUTRAL`: factual or does not clearly express an emotion.
- `NEGATIVE`: expresses dissatisfaction, frustration, or a problem.

## Quality checks
1. Apply the same definitions to every sentence.
2. Use the full sentence as evidence.
3. Do not infer personal details or emotions that are not expressed.
4. Flag ambiguous examples for review instead of guessing.
5. Check that every row has one valid intent and one valid sentiment label.
6. Run the validation script: `python tools/validate_annotations.py ai-data-annotation-quality-review/sample_annotations.csv`.

## Files
- `annotation_guidelines.md`: labelling definitions and decision rules
- `sample_annotations.csv`: fictional sample sentences with labels
- `quality_review.md`: review checks and identified edge cases
- `../tools/validate_annotations.py`: reusable CSV validation script

## Limitations
This is a small fictional practice dataset. It is not customer data and does not represent a production annotation task or independently measured annotation accuracy.
