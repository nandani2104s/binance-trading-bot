import logging

def place_futures_order(client_wrapper, symbol, side, order_type, quantity, price=None):
    client = client_wrapper.client
    try:
        logging.info(f"Attempting {order_type} {side} order for {symbol} (Qty: {quantity})")
        
        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
        }
        
        if order_type.upper() == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        response = client.futures_create_order(**params)
        
        logging.info(f"Order Success: OrderID {response.get('orderId')}")
        return response
    except Exception as e:
        logging.error(f"API Error: {e}")
        return {"error": str(e)}