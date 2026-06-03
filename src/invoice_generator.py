from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer
)

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

from src.config import INVOICE_DIR


class InvoiceGenerator:

    @staticmethod
    def generate(order, subtotal, discount, final_amount):

        pdf_file = (
            f"{INVOICE_DIR}/{order['order_id']}.pdf"
        )

        doc = SimpleDocTemplate(pdf_file)

        styles = getSampleStyleSheet()

        elements = []

        elements.append(
            Paragraph(
                f"Invoice - {order['order_id']}",
                styles["Title"]
            )
        )

        elements.append(Spacer(1, 20))

        customer = order["customer"]

        customer_info = f"""
        <b>Customer Information</b><br/>
        Name: {customer['name']}<br/>
        Contact: {customer['contact']}<br/>
        Email: {customer['email']}<br/>
        Address: {customer['address']}
        """

        elements.append(
            Paragraph(customer_info, styles["Normal"])
        )

        elements.append(Spacer(1, 20))

        table_data = [[
            "Item ID",
            "Description",
            "Qty",
            "Unit Price",
            "Amount"
        ]]

        for item in order["line_items"]:

            amount = (
                item["quantity"]
                * item["unit_price"]
            )

            table_data.append([
                item["item_id"],
                item["description"],
                str(item["quantity"]),
                f"${item['unit_price']:.2f}",
                f"${amount:.2f}"
            ])

        table_data.append(
            ["", "", "", "Subtotal",
             f"${subtotal:.2f}"]
        )

        table_data.append(
            ["", "", "", "Discount",
             f"${discount:.2f}"]
        )

        table_data.append(
            ["", "", "", "Final Amount",
             f"${final_amount:.2f}"]
        )

        table = Table(table_data)

        table.setStyle(TableStyle([
            ('GRID', (0, 0), (-1, -1), 1,
             colors.black),

            ('BACKGROUND', (0, 0), (-1, 0),
             colors.lightblue),

            ('FONTNAME', (0, 0), (-1, 0),
             'Helvetica-Bold')
        ]))

        elements.append(table)

        doc.build(elements)

        return pdf_file