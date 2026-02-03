import logging
from binance.enums import *
from .client import get_client
from .validators import validate_order

logger = logging.getLogger(__name__)

def place_order(symbol, side, order_type, quantity, price=None):
    validate_order(order_type, price)
    client = get_client()

    try:
        logger.info(f"Placing order: {symbol} {side} {order_type} {quantity} {price}")
        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=FUTURE_ORDER_TYPE_MARKET,
                quantity=quantity
            )
        else:
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=FUTURE_ORDER_TYPE_LIMIT,
                quantity=quantity,
                price=price,
                timeInForce=TIME_IN_FORCE_GTC
            )

        print("Order placed successfully")
        print(order)
        logger.info(order)

    except Exception as e:
        logger.error(str(e))
        print("Order failed:", e)