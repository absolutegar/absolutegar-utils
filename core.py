import logging

class CryptoProcessor:
    def __init__(self, validator):
        self.validator = validator
        self.logger = logging.getLogger(__name__)

    def process_stream(self, data_stream):
        for entry in data_stream:
            if not self._is_valid(entry):
                self.logger.warning(f"Invalid data packet: {entry}")
                continue
            self._execute(entry)

    def _is_valid(self, entry):
        return (
            isinstance(entry, dict) and
            "tx_hash" in entry and
            isinstance(entry.get("amount"), (int, float))
        )

    def _execute(self, entry):
        self.logger.info(f"Processing {entry['tx_hash']}")

def main(stream):
    processor = CryptoProcessor(validator=None)
    processor.process_stream(stream)

if __name__ == "__main__":
    data = [{"tx_hash": "0x123", "amount": 100}, {"tx_hash": "bad"}]
    main(data)