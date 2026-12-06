import os

def main():
    print(f"text$./venv.py Your current virtual env is {os.environ.get("VIRTUAL_ENV")}")

if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print(error)