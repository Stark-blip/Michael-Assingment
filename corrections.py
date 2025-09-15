from datetime import datetime, timedelta

class DuplicateVisitorError(Exception):
    def __init__(self,name):
        self.message = f"visitor has already signed in last no back to back visitors"
        super().__init__(self.message)

filename = "guest.txt"

def main():
    global filename
    try:
        with open(filename, "r", encoding="utf-8") as f:
            pass
    except FileNotFoundError:
        with open(filename, "w", encoding="utf-8") as f:
            pass
visitor = input("Your Name: ")
try:
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()
        last_visitor = lines[-1].split(" | ")[0] if lines else None
        last_time = lines[-1].split(" | ")[1].strip() if lines else None
        if visitor == last_visitor:
            raise DuplicateVisitorError(visitor)
        if last_time:
            last_time = datetime.fromisoformat(last_time)
            now = datetime.now()
            if now - last_time < timedelta(minutes=5):
                wait = 300 - int((now - last_time).total_seconds())
                print(f"Please wait {wait} seconds before the next visitor can sign in.")
                exit()
        
        with open(filename, "a", encoding="utf-8") as f:
            f.write(f"{visitor} | {datetime.now()}\n")
        print("visitor successfully signed in")
except DuplicateVisitorError as e:
    print("error:", e)
