from core.chat import ask_jax
from core.ai import get_response
from config import APP_NAME, VERSION

def banner():
    print("=" * 50)
    print(f"{APP_NAME} v{VERSION}")
    print("=" * 50)
    
def main():
    banner()
    
    print("JAX Başlatılıyor... ")
    print("Sistem hazır.\n")
    
    while True:
        user = input("Sen> ")
        
        if user.lower() =="çık":
            print("JAX > Görüşürüz!")
            break
        
        response = ask_jax(user)
        print(f"JAX > {response}")
        
if __name__ == "__main__":
    main()