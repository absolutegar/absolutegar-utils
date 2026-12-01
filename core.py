import logging

class ValidationError(Exception):
    pass

def validate_payload(data: dict) -> bool:
    if not isinstance(data, dict):
        return False
    if 'address' not in data or not isinstance(data['address'], str):
        return False
    if 'amount' not in data or not isinstance(data['amount'], (int, float)):
        return False
    return True

def process_stream(data_stream: list):
    for item in data_stream:
        try:
            if not validate_payload(item):
                raise ValidationError(f"invalid payload structure: {item}")
            
            execute_transaction(item)
            
        except ValidationError as e:
            logging.error(f"validation failure: {e}")
            continue
        except Exception as e:
            logging.critical(f"unexpected processing error: {e}")

def execute_transaction(payload: dict):
    addr = payload['address']
    amt = payload['amount']
    logging.info(f"processing {amt} to {addr}")