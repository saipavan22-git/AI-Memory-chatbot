from database import initialize_database

from memory import (
    get_or_create_user,
    save_memories,
    display_memories,
)

from chatbot import chat


def main():

    initialize_database()

    print("=" * 50)
    print("      AI Memory Chatbot")
    print("=" * 50)

    username = input("\nEnter username: ").strip().lower()

    user_id = get_or_create_user(username)

    print(f"\nWelcome {username}")
    print("Type 'exit' to quit.\n")

    while True:

        message = input("You: ").strip()

        if message.lower() == "exit":
            print("\nGoodbye!")
            break

        try:
            reply, new_memories = chat(user_id, message)
            save_memories(user_id, new_memories)
            print("\nBot:", reply)
            print()
        except Exception as e:
            print("\nError:", e)
            print()


if __name__ == "__main__":
    main()