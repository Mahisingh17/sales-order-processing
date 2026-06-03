from src.processor import (
    SalesOrderProcessor
)

if __name__ == "__main__":

    processor = SalesOrderProcessor(
        "data/orders.json"
    )

    processor.process()

    print(
        "Order processing completed."
    )