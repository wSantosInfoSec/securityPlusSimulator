from questions import questions
from config import FEEDBACK_ATIVO, USAR_TIMER, TEMPO_POR_QUESTAO
from timer import iniciar_timer
import threading

def mostrar_pergunta(q):
    print("\n" + "-" * 50)
    print(q["question"])
    print()

    for key, value in q["options"].items():
        print(f"{key}) {value}")

def escolher_quantidade(total):
    while True:
        try:
            print(f"\nQuantas questões você deseja responder?")
            print(f"(Disponíveis: {total})")
            limite = int(input("👉 "))

            if 1 <= limite <= total:
                return limite
            else:
                print(f"❌ Digite um número entre 1 e {total}.")
        except ValueError:
            print("❌ Entrada inválida. Digite apenas números.")

def main():
    pontuacao = 0
    total_questoes = len(questions)

    print("🛡️ Simulado CompTIA Security+")

    limite = escolher_quantidade(total_questoes)
    perguntas_selecionadas = questions[:limite]

    print(f"\n✅ Iniciando simulado com {limite} questões.")
    print("Digite a alternativa correta (A, B, C ou D)\n")

    for idx, q in enumerate(perguntas_selecionadas, start=1):
        print(f"\nQuestão {idx}/{limite}")
        mostrar_pergunta(q)

        if not FEEDBACK_ATIVO and USAR_TIMER:
            threading.Thread(
                target=iniciar_timer,
                args=(TEMPO_POR_QUESTAO,),
                daemon=True
            ).start()

        resposta = input("\nSua resposta: ").strip().upper()

        if resposta == q["correct"]:
            pontuacao += 1
            if FEEDBACK_ATIVO:
                print("✅ Resposta correta!")
        else:
            if FEEDBACK_ATIVO:
                print("❌ Resposta incorreta.")
                print(f"Correta: {q['correct']}")

        if FEEDBACK_ATIVO:
            print(f"📘 {q['explanation']}")

        input("\nPressione ENTER para continuar...")

    print("\n" + "=" * 50)
    print("✅ Simulado finalizado!")
    print(f"Pontuação: {pontuacao}/{limite}")
    print("=" * 50)

if __name__ == "__main__":
    main()