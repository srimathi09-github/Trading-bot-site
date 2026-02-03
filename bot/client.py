class MockBinanceClient:
    def futures_create_order(self, **params):
        return {
            "orderId": 999999,
            "symbol": params["symbol"],
            "status": "FILLED",
            "executedQty": params["quantity"],
            "avgPrice": "42000.00",
            "type": params["type"],
            "side": params["side"]
        }

def get_client():
    # Using mock client because testnet API key is unavailable
    return MockBinanceClient()
