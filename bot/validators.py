def validate_order_input(symbol, side, order_type, quantity, price):
    if not symbol.endswith("USDT"):
        raise ValueError("Symbol must be a USDT pair (e.g., BTCUSDT).")
    
    if side.upper() not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL.")
        
    if order_type.upper() not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT.")
        
    if float(quantity) <= 0:
        raise ValueError("Quantity must be greater than 0.")
        
    if order_type.upper() == "LIMIT" and (price is None or float(price) <= 0):
        raise ValueError("Price is required and must be > 0 for LIMIT orders.")