import time
import random
from functools import wraps
from shared.telemetry import log_error_to_telemetry

# Fallback logic placeholder
def fallback_response():
    return {"status": "fallback", "message": "Service temporarily unavailable, using cached response."}

def retry_with_fallback(max_retries=3, backoff_factor=2, fallback=None):
    """
    Retry wrapper for API calls with exponential backoff and fallback.

    :param max_retries: Number of retry attempts
    :param backoff_factor: Backoff multiplier in seconds
    :param fallback: Function to call for fallback response if all retries fail
    """

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            retry_count = 0
            while retry_count < max_retries:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    retry_count += 1
                    wait_time = backoff_factor ** retry_count
                    print(f"⚠️ API call failed: {e}, retrying in {wait_time}s... ({retry_count}/{max_retries})")
                    time.sleep(wait_time)

            # After retries exhausted → fallback
            if fallback:
                print("🚨 All retries failed. Using fallback response.")
                return fallback()
            else:
                raise Exception("API call failed after retries, no fallback available")

        return wrapper

    return decorator

# Example usage
@retry_with_fallback(max_retries=3, backoff_factor=1, fallback=fallback_response)
def unstable_api_call():
    # Simulate random API failure
    if random.random() < 0.7:  # 70% failure rate
        raise Exception("Simulated API failure!")
    return {"status": "success", "data": "Live API response"}

if __name__ == "__main__":
    response = unstable_api_call()
    print(response)
