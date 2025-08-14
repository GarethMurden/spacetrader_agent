import json

def auth():
	pass

def load_json(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        return json.loads(f.read())

if __name__ == '__main__':
	main()
