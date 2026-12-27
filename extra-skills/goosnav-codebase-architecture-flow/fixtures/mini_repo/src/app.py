from data import load_items

def main():
    items = load_items()
    return {'count': len(items), 'items': items}

if __name__ == '__main__':
    print(main())
