from decimal import Decimal
from src.logger import logger


class OrderValidator:

    @staticmethod
    def validate(order):

        required_fields = [
            "order_id",
            "customer",
            "line_items",
            "total"
        ]

        for field in required_fields:
            if field not in order:
                raise ValueError(
                    f"Missing required field: {field}"
                )

        calculated_total = Decimal("0.00")

        for item in order["line_items"]:

            quantity = item.get("quantity")
            unit_price = item.get("unit_price")

            if quantity is None:
                raise ValueError(
                    f"Missing quantity in {order['order_id']}"
                )

            if unit_price is None:
                raise ValueError(
                    f"Missing unit_price in {order['order_id']}"
                )

            if quantity <= 0:
                raise ValueError(
                    f"Invalid quantity in {order['order_id']}"
                )

            if unit_price <= 0:
                raise ValueError(
                    f"Invalid unit price in {order['order_id']}"
                )

            calculated_total += (
                Decimal(str(quantity))
                * Decimal(str(unit_price))
            )

        given_total = Decimal(str(order["total"]))

        if calculated_total != given_total:

            logger.error(
                f"TOTAL MISMATCH | "
                f"Order={order['order_id']} | "
                f"Calculated={calculated_total} | "
                f"Given={given_total}"
            )

            return False, calculated_total

        return True, calculated_total