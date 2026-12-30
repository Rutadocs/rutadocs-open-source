# Rutadocs Open Source

Rutadocs is a document-preparation platform that helps people organise the supporting documents needed for major life applications, such as studying or relocating abroad. It brings checklists, deadlines and financial planning together so applicants can see what is required, what they already have, and what still needs attention.

This repository is the public, open-source home for safe standalone utilities and documentation shared by Rutadocs. It contains no production code, credentials, secrets or personal data.

## Proof-of-funds calculator

`proof_of_funds.py` is a small, dependency-free Python utility that estimates the funds an applicant may need to show. It accounts for:

- tuition for the first year of study;
- monthly living costs over a chosen number of months;
- one-off travel costs;
- additional monthly living costs for each dependant; and
- currency conversion, using an exchange rate supplied by the caller.

The calculator returns an itemised breakdown as well as totals in both the destination currency and the converted currency, so the figures can be checked line by line. It is a planning aid only: always confirm current requirements and exchange rates with the relevant institution or authority.

### Example

    from proof_of_funds import calculate_proof_of_funds

    result = calculate_proof_of_funds(
        tuition=18000,
        monthly_living=1200,
        months=12,
        travel=1500,
        dependants=1,
        dependant_monthly_living=600,
        exchange_rate=0.92,
    )
    print(result.total)            # total in the destination currency
    print(result.converted_total)  # total after currency conversion

## Running the tests

The tests use only the Python standard library:

    python -m unittest test_proof_of_funds.py

## Contributing

Issues and pull requests that improve these utilities or their documentation are welcome. Please do not include personal documents, credentials or other sensitive information in issues or contributions.
