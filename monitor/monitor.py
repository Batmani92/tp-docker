import time

def parse_logs():
    try:
        with open("/logs/api.log", "r") as f:
            lines = f.readlines()
        total = len(lines)
        errors = sum(1 for l in lines if "ERROR" in l)
        print(f"Total requêtes: {total}, Erreurs: {errors}")
    except FileNotFoundError:
        print("Pas de logs pour le moment.")

if __name__ == "__main__":
    while True:
        parse_logs()
        time.sleep(10)
