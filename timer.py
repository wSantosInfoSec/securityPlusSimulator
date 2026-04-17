import time
import sys

def iniciar_timer(tempo):
    for restante in range(tempo, 0, -1):
        sys.stdout.write(f"\r⏳ Tempo restante: {restante}s ")
        sys.stdout.flush()
        time.sleep(1)
    print("\n⏰ Tempo esgotado!")