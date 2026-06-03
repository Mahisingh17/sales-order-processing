import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = os.path.join(BASE_DIR, "data")
LOG_DIR = os.path.join(BASE_DIR, "logs")
INVOICE_DIR = os.path.join(BASE_DIR, "invoices")

os.makedirs(LOG_DIR, exist_ok=True)
os.makedirs(INVOICE_DIR, exist_ok=True)

LOG_FILE = os.path.join(LOG_DIR, "sales_order.log")