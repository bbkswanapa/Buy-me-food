import json
import requests

def khalti_payment(product, txn):
    print(txn.amount)
    payload = {
        "return_url": "http://localhost:8000/product/callback/",
        "website_url": "https://kmc.com/",
        "amount": int(txn.amount * 100),
        "purchase_order_id": txn.id,
        "purchase_order_name": txn.name,
        "customer_info": {
            "name": txn.full_name,
            "email": "dummy@gmail.com",
            "phone": txn.phone,
        },
        "product_details": [
            {
                "identity": product.id,
                "name": txn.name,
                "total_price": int(txn.amount*100),
                "quantity": txn.qty,
                "unit_price": int(txn.amount*100),
            }
        ],
    }


    khalti_url = "https://dev.khalti.com/api/v2/epayment/initiate/"
    headers = {
        "Authorization":"key ba8efafdda414b00bc80ec49b2600af9",# use live secret key from khalti dashboard
        "Content-Type": "application/json",
    }
    r = requests.post(url=khalti_url, headers=headers, data=json.dumps(payload))
    if r.status_code == 200:
        return r.json()
    else:
        return {
            "error":"failure"
        }
