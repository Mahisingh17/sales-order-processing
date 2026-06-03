import json
from decimal import Decimal

from src.validator import OrderValidator
from src.invoice_generator import InvoiceGenerator
from src.logger import logger


class SalesOrderProcessor:

    DISCOUNT_PERCENT = Decimal("0.10")

    def __init__(self, json_file):
        self.json_file = json_file

    def load_orders(self):

        with open(
            self.json_file,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    def process(self):

        data = self.load_orders()

        orders = data.get("orders", [])

        logger.info(
            f"Total Orders Found: {len(orders)}"
        )

        for order in orders:

            try:

                logger.info(
                    f"Processing {order['order_id']}"
                )

                valid, subtotal = (
                    OrderValidator.validate(order)
                )

                if not valid:

                    logger.warning(
                        f"Skipping "
                        f"{order['order_id']}"
                    )

                    continue

                discount = Decimal("0.00")

                if subtotal > Decimal("5000"):
                    discount = (
                        subtotal
                        * self.DISCOUNT_PERCENT
                    )

                final_amount = (
                    subtotal - discount
                )

                pdf_file = (
                    InvoiceGenerator.generate(
                        order,
                        subtotal,
                        discount,
                        final_amount
                    )
                )

                logger.info(
                    f"Invoice Generated: {pdf_file}"
                )

            except Exception as error:

                logger.exception(
                    f"Error Processing "
                    f"{order.get('order_id')} "
                    f"| {str(error)}"
                )