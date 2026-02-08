# demo_complex_traceback.py
import json
import traceback_ai

# Custom exception types for clearer messages in the traceback
class ConfigError(Exception):
    pass

class DatabaseError(Exception):
    pass

class ProcessingError(Exception):
    pass

class ServiceError(Exception):
    pass


def read_config(path="config/settings.json"):
    """
    Simulate reading a configuration file that doesn't exist.
    Raises ConfigError from FileNotFoundError.
    """
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return json.load(fh)
    except FileNotFoundError as e:
        # Add context and chain the original exception
        raise ConfigError(f"Unable to find configuration file at '{path}'.") from e


def connect_db(conn_str="postgres://10.0.0.1:5432/app"):
    """
    Simulate a database connection failure.
    """
    # Simulate a low-level connection error
    raise ConnectionError(f"TCP connect failed to {conn_str} (timeout)")


def fetch_user(user_id):
    """
    Try to connect to DB and fetch a user; catches low-level connection errors
    and raises a higher level DatabaseError.
    """
    try:
        connect_db()
    except ConnectionError as e:
        raise DatabaseError(f"Failed to fetch user {user_id} from DB.") from e

    # pretend we would return something if connection succeeded
    return {"id": user_id, "profile": '{"name": "Alice"}'}


def parse_profile(profile_raw):
    """
    Parse a JSON profile string; intentionally uses invalid JSON to force JSONDecodeError.
    """
    try:
        # profile_raw might be malformed JSON
        return json.loads(profile_raw)
    except json.JSONDecodeError as e:
        raise ValueError("Profile JSON is malformed.") from e


def enrich_profile(profile_dict):
    """
    Attempt to convert age field to int; triggers a ValueError if it's not numeric.
    Wrap that into a ProcessingError.
    """
    try:
        age_raw = profile_dict.get("age")  # Could be None or a string like "twenty"
        # This will raise TypeError if age_raw is None, or ValueError if non-numeric
        age = int(age_raw)
        # pretend to do more enrichment
        profile_dict["age"] = age
        return profile_dict
    except Exception as e:
        raise ProcessingError("Failed to enrich user profile (age conversion).") from e


def transform_user(user_id):
    """
    Orchestrates fetching, parsing and enriching a user profile. Chains errors upward.
    """
    user = fetch_user(user_id)  # may raise DatabaseError
    profile_raw = user.get("profile")

    # Introduce an extra layer: if profile_raw is missing, raise AttributeError and chain it
    if profile_raw is None:
        raise AttributeError("User profile missing 'profile' field.")

    profile = parse_profile(profile_raw)  # may raise ValueError
    enriched = enrich_profile(profile)     # may raise ProcessingError

    # Introduce a runtime error by doing a nonsensical operation
    try:
        # cause TypeError if something unexpected happens
        result = enriched["age"] + " years"
    except Exception as e:
        raise ProcessingError("Failed to format enriched profile for display.") from e

    return result


def process_transaction(tx_id):
    """
    Higher-level function that simulates a transaction processing pipeline and
    raises a ServiceError chaining any lower-level exception.
    """
    try:
        # Deliberately call transform_user which will trigger nested errors
        user_summary = transform_user(tx_id)
        # simulate another operation that fails: division by zero
        x = 1 / 0
        return f"Processed {user_summary} with result {x}"
    except Exception as e:
        raise ServiceError(f"Transaction {tx_id} could not be completed.") from e


def run_app():
    """
    Application entrypoint that first attempts to load config, then run processing.
    Any exception bubbles out (uncaught) to create a big traceback.
    """
    # Attempt to read configuration (this will fail and raise ConfigError)
    config = read_config()  # raises ConfigError from FileNotFoundError

    # Use some config value (if it existed) to choose an ID
    tx_id = config.get("transaction_id", "txn-0001")

    # Process the transaction (will raise ServiceError chaining lower-level exceptions)
    result = process_transaction(tx_id)
    print(result)


if __name__ == "__main__":
    run_app()