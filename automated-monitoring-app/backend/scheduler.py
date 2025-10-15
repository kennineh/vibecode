
import requests

API_URL = "http://127.0.0.1:8000"

def run_scheduler():
    print("--- Running Scheduled Checks ---")
    try:
        response = requests.get(f"{API_URL}/api/metrics")
        response.raise_for_status()
        metrics = response.json()

        for metric in metrics:
            print(f"Checking metric: {metric['name']}")
            check_response = requests.post(f"{API_URL}/api/check/{metric['id']}")
            check_response.raise_for_status()
            print(f"Check result: {check_response.json()['status']}")

    except requests.exceptions.RequestException as e:
        print(f"Error running scheduler: {e}")

if __name__ == "__main__":
    run_scheduler()
