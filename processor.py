import logging
from typing import Any, Dict

class DataProcessor:
    def __init__(self, schema: Dict[str, type]) -> None:
        self.schema = schema

    def validate(self, data: Any) -> bool:
        if not isinstance(data, dict):
            return False
        return all(k in data and isinstance(data[k], v) for k, v in self.schema.items())

    def run(self, input_stream: Any) -> None:
        for item in input_stream:
            try:
                if not self.validate(item):
                    logging.warning(f"invalid schema format: {item}")
                    continue
                self.process(item)
            except Exception as e:
                logging.error(f"processing error: {e}")

    def process(self, data: Dict[str, Any]) -> None:
        pass

if __name__ == "__main__":
    schema = {"amount": float, "currency": str}
    processor = DataProcessor(schema)
    processor.run([{"amount": 10.5, "currency": "BTC"}, {"amount": "invalid"}])