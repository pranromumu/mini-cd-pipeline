import os 
from src.calc import add 
 
def main(): 
    api_key = os.getenv('API_KEY', 'not-set') 
    print(f"API Key configured: {bool(api_key)}") 
    print(f"2 + 3 = {add(2, 3)}") 
 
if __name__ == '__main__': 
    main() 
