import time
from ccpayments_gateway import CCPayments

# Replace with your actual App ID and App Secret
APP_ID = "xxxx"
APP_SECRET = "xxxxxx"

client = CCPayments(app_id=APP_ID, app_secret=APP_SECRET)

def main():
    print("Testing CCPayments Gateway Library...")

    # Test Create Invoice URL
    print("\nTesting Create Invoice URL...")
    #order_id = str(int(time.time()))
    order_id = "1709889675676"
    response = client.create_invoice_url(
        order_id=order_id,
        price="0.05",
        price_coin_id="1891"
    )
    print(response)

    # Test Get Order Info to check payment status
    print("\nTesting Get Order Info for payment status...")
    # Replace with a real order ID that has payments
    order_id_to_check = "1709889675676" 
    response = client.get_invoice_order_info(order_id=order_id_to_check)
    print(response)


if __name__ == "__main__":
    main()
