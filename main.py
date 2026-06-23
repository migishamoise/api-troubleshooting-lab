import requests
import json
from datetime import datetime
from colorama import init, Fore

init(autoreset=True)


def log_error(url, method, error):
    with open("error_log.txt", "a") as f:
        f.write(f"\n[{datetime.now()}]")
        f.write(f"\nURL: {url}")
        f.write(f"\nMETHOD: {method}")
        f.write(f"\nERROR: {error}")
        f.write("\n" + "-" * 50 + "\n")


def pretty_print(response):
    print(Fore.YELLOW + f"\nStatus Code: {response.status_code}")

    try:
        data = response.json()
        print(Fore.GREEN + "\nResponse JSON:")
        print(json.dumps(data, indent=2)[:800])
    except:
        print(Fore.GREEN + "\nResponse Text:")
        print(response.text[:800])


def send_request(method, url, headers=None, body=None):
    print(Fore.CYAN + f"\n🔍 {method} Request → {url}")

    try:
        if method == "GET":
            response = requests.get(url, headers=headers, timeout=5)

        elif method == "POST":
            response = requests.post(url, headers=headers, json=body, timeout=5)

        else:
            print("Unsupported method")
            return

        pretty_print(response)

    except Exception as e:
        print(Fore.RED + f"⛔ ERROR: {e}")
        log_error(url, method, str(e))


def get_headers():
    raw = input("Enter headers JSON (or press enter): ").strip()

    if raw == "":
        return None

    try:
        return json.loads(raw)
    except:
        print("⚠️ Invalid headers JSON → ignoring")
        return None


def get_body():
    raw = input("Enter JSON body (or press enter): ").strip()

    if raw == "":
        return None

    try:
        return json.loads(raw)
    except:
        print("⚠️ Invalid body JSON → request cancelled")
        return "__CANCEL__"


def menu():
    while True:
        print(Fore.MAGENTA + "\n===== MINI POSTMAN v2 CLEAN =====")
        print("1. GET Request")
        print("2. POST Request")
        print("3. Exit")

        choice = input("\nSelect option: ").strip()

        if choice == "1":
            url = input("Enter URL: ").strip()
            headers = get_headers()
            send_request("GET", url, headers=headers)

        elif choice == "2":
            url = input("Enter URL: ").strip()
            headers = get_headers()
            body = get_body()

            if body == "__CANCEL__":
                print("Request cancelled due to invalid JSON.")
                continue

            send_request("POST", url, headers=headers, body=body)

        elif choice == "3":
            print("Goodbye 👋")
            break

        else:
            print("Invalid option")


if __name__ == "__main__":
    menu()