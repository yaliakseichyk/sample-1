import re

from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from mortgage.models import MortgageCalculation

MORTGAGE_TERM_REGEX = re.compile(r"\d{1,13}(\.\d*)? (month|year)s?")


class CreateMortgageCalculationSerializer(serializers.Serializer):
    purchase_price = serializers.DecimalField(
        write_only=True,
        max_digits=15,
        decimal_places=2,
        min_value=0,
    )
    interest_rate = serializers.DecimalField(
        write_only=True,
        max_digits=5,
        decimal_places=2,
        min_value=0,
        max_value=100,
    )
    down_payment_in_dollars = serializers.DecimalField(
        write_only=True,
        max_digits=15,
        decimal_places=2,
        min_value=0,
        required=False,
        allow_null=True,
    )
    down_payment_in_percents = serializers.DecimalField(
        write_only=True,
        max_digits=5,
        decimal_places=2,
        min_value=0,
        max_value=100,
        required=False,
        allow_null=True,
    )
    mortgage_term = serializers.RegexField(
        regex=MORTGAGE_TERM_REGEX,
        max_length=23,
    )

    def validate(self, attrs):
        """
        Ensure exactly one type of down payment is provided and that it is
        less than the purchase price.
        """
        down_payment_in_percents = attrs.get("down_payment_in_percents")
        down_payment_in_dollars = attrs.get("down_payment_in_dollars")

        has_percent_down_payment = down_payment_in_percents is not None
        has_dollar_down_payment = down_payment_in_dollars is not None

        if has_percent_down_payment and has_dollar_down_payment:
            raise ValidationError(
                "Specify only one of down_payment_in_percents or "
                "down_payment_in_dollars."
            )

        if not has_percent_down_payment and not has_dollar_down_payment:
            raise ValidationError(
                "Specify either down_payment_in_percents or "
                "down_payment_in_dollars."
            )

        purchase_price = attrs.get("purchase_price")

        if (
            down_payment_in_dollars is not None
            and purchase_price <= down_payment_in_dollars
        ):
            raise ValidationError(
                "Down payment cannot be greater than or equal to "
                "purchase price."
            )

        return attrs


class ListGetMortgageCalculationSerializer(serializers.ModelSerializer):
    mortgage_term = serializers.SerializerMethodField()

    class Meta:
        model = MortgageCalculation
        fields = (
            "id",
            "mortgage_term",
            "monthly_payment",
            "interest_rate",
            "total_amount",
            "total_over_loan_term",
        )
        read_only_fields = (
            "id",
            "mortgage_term",
            "monthly_payment",
            "interest_rate",
            "total_amount",
            "total_over_loan_term",
        )

    def get_mortgage_term(self, instance: MortgageCalculation):
        return instance.mortgage_term_in_months / 12
