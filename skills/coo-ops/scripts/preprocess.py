import json, sys

def main() -> None:
    print(json.dumps({'status': 'ok', 'args': sys.argv[1:]}, indent=2))

if __name__ == '__main__':
    main()
