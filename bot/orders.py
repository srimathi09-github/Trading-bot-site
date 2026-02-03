from bot.logging_config import setup_logger

logger = setup_logger()

def place_order(client, order_params):
    try:
        logger.info(f"REQUEST: {order_params}")

        response = client.futures_create_order(**order_params)

        logger.info(f"RESPONSE: {response}")
        return response

    except Exception as error:
        logger.error(f"ERROR: {error}")
        raise
