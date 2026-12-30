"""Proof-of-funds calculator.

Estimates the funds an applicant may need to show for study or relocation:
tuition, monthly living costs over a number of months, travel, additional
living costs for dependants, and currency conversion at a caller-supplied
exchange rate. This is a planning aid only; always confirm current
requirements and exchange rates with the relevant institution or authority.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")


def _money(value) -> Decimal:
    return Decimal(str(value)).quantize(CENT, rounding=ROUND_HALF_UP)


def _non_negative(name: str, value) -> Decimal:
    amount = Decimal(str(value))
    if amount < 0:
        raise ValueError(f"{name} must not be negative")
    return amount


def _positive_int(name: str, value, *, allow_zero: bool = False) -> int:
    if isinstance(value, bool) or int(value) != value:
        raise ValueError(f"{name} must be a whole number")
    value = int(value)
    if value < 0 or (value == 0 and not allow_zero):
        raise ValueError(f"{name} must be {'zero or more' if allow_zero else 'at least 1'}")
    return value


def convert_currency(amount, exchange_rate) -> Decimal:
    """Convert amount using exchange_rate units per destination unit."""
    rate = Decimal(str(exchange_rate))
    if rate <= 0:
        raise ValueError("exchange_rate must be greater than zero")
    return _money(_non_negative("amount", amount) * rate)


@dataclass(frozen=True)
class ProofOfFunds:
    """Itemised proof-of-funds estimate."""

    tuition: Decimal
    living: Decimal
    travel: Decimal
    dependants_cost: Decimal
    months: int
    dependants: int
    exchange_rate: Decimal
    total: Decimal
    converted_total: Decimal

    def as_dict(self) -> dict:
        return {
            "tuition": str(self.tuition),
            "living": str(self.living),
            "travel": str(self.travel),
            "dependants_cost": str(self.dependants_cost),
            "months": self.months,
            "dependants": self.dependants,
            "exchange_rate": str(self.exchange_rate),
            "total": str(self.total),
            "converted_total": str(self.converted_total),
        }


def calculate_proof_of_funds(
    tuition=0,
    monthly_living=0,
    months=12,
    travel=0,
    dependants=0,
    dependant_monthly_living=0,
    exchange_rate=1,
) -> ProofOfFunds:
    """Calculate an itemised proof-of-funds estimate.

    All amounts are in the destination currency, except the converted total,
    which multiplies the total by exchange_rate. Living costs cover the
    applicant for the given number of months; each dependant adds
    dependant_monthly_living per month for the same period.
    """
    months = _positive_int("months", months)
    dependants = _positive_int("dependants", dependants, allow_zero=True)
    tuition_cost = _money(_non_negative("tuition", tuition))
    living_cost = _money(_non_negative("monthly_living", monthly_living) * months)
    travel_cost = _money(_non_negative("travel", travel))
    dependants_cost = _money(
        _non_negative("dependant_monthly_living", dependant_monthly_living)
        * dependants
        * months
    )
    total = _money(tuition_cost + living_cost + travel_cost + dependants_cost)
    return ProofOfFunds(
        tuition=tuition_cost,
        living=living_cost,
        travel=travel_cost,
        dependants_cost=dependants_cost,
        months=months,
        dependants=dependants,
        exchange_rate=Decimal(str(exchange_rate)),
        total=total,
        converted_total=convert_currency(total, exchange_rate),
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Estimate proof of funds.")
    parser.add_argument("--tuition", type=float, default=0)
    parser.add_argument("--monthly-living", type=float, default=0)
    parser.add_argument("--months", type=int, default=12)
    parser.add_argument("--travel", type=float, default=0)
    parser.add_argument("--dependants", type=int, default=0)
    parser.add_argument("--dependant-monthly-living", type=float, default=0)
    parser.add_argument("--exchange-rate", type=float, default=1)
    args = parser.parse_args()
    result = calculate_proof_of_funds(**vars(args))
    for label, value in result.as_dict().items():
        print(f"{label}: {value}")


if __name__ == "__main__":
    main()
