
import json
import pathlib as p
from datetime import datetime

NOTES_FILE = p.Path("notes.json")


def load_notes():
    if not NOTES_FILE.exists():
        return []

    try:
        with NOTES_FILE.open("r", encoding="utf-8") as file:
            notes = json.load(file)
            return notes if isinstance(notes, list) else []
    except (json.JSONDecodeError, OSError):
        print("Warning: Could not load notes. Starting with an empty list.")
        return []


def save_notes(notes):
    with NOTES_FILE.open("w", encoding="utf-8") as file:
        json.dump(notes, file, indent=4, ensure_ascii=False)


def create_note(notes):
    new_id = max((note["id"] for note in notes), default=0) + 1

    title = input("Note title: ").strip()
    if not title:
        print("Title cannot be empty!")
        return

    content = input("Note content: ").strip()
    if not content:
        print("Content cannot be empty!")
        return

    timestamp = datetime.now().isoformat(timespec="seconds")

    note = {
        "id": new_id,
        "title": title,
        "content": content,
        "created_at": timestamp,
        "updated_at": timestamp
    }

    notes.append(note)
    save_notes(notes)

    print(f"Note '{title}' created successfully!")


def list_notes(notes):
    if not notes:
        print("No notes found!")
        return

    print("\n========= YOUR NOTES =========")

    for note in notes:
        print(f"[{note['id']}] {note['title']}")
        print(f"    Created: {note['created_at']}")

    print("==============================")


def read_note(notes):
    try:
        note_id = int(input("Enter note ID: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return

    for note in notes:
        if note["id"] == note_id:
            print("\n========== NOTE ==========")
            print(f"Title: {note['title']}")
            print(f"\nContent:\n{note['content']}")
            print(f"\nCreated: {note['created_at']}")
            print(f"Updated: {note['updated_at']}")
            print("==========================")
            return

    print("Note not found!")


def edit_note(notes):
    try:
        note_id = int(input("Enter note ID: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return

    for note in notes:
        if note["id"] == note_id:
            new_title = input("New title (empty to keep): ").strip()
            new_content = input("New content (empty to keep): ").strip()

            if not new_title and not new_content:
                print("No changes made.")
                return

            if new_title:
                note["title"] = new_title

            if new_content:
                note["content"] = new_content

            note["updated_at"] = datetime.now().isoformat(timespec="seconds")
            save_notes(notes)

            print("Note updated successfully!")
            return

    print("Note not found!")


def delete_note(notes):
    try:
        note_id = int(input("Enter note ID: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return

    for note in notes:
        if note["id"] == note_id:
            confirm = input(f"Delete '{note['title']}'? (y/n): ").strip().lower()

            if confirm == "y":
                notes.remove(note)
                save_notes(notes)
                print("Note deleted successfully!")
            else:
                print("Deletion cancelled!")

            return

    print("Note not found!")


def search_notes(notes):
    query = input("Search: ").strip().lower()

    if not query:
        print("Search query cannot be empty!")
        return

    results = [
        note for note in notes
        if query in note["title"].lower()
        or query in note["content"].lower()
    ]

    if not results:
        print("No matching notes found!")
        return

    print(f"\nFound {len(results)} results:\n")

    for note in results:
        print(f"[{note['id']}] {note['title']}")
        print(f"    {note['content']}")


def main():
    notes = load_notes()

    while True:
        print("\n========================")
        print("       QUICKNOTE")
        print("========================")
        print("1. Create note")
        print("2. List notes")
        print("3. Read note")
        print("4. Edit note")
        print("5. Delete note")
        print("6. Search notes")
        print("0. Exit")
        print("========================")

        choice = input("Select an option: ").strip()

        if choice == "1":
            create_note(notes)
        elif choice == "2":
            list_notes(notes)
        elif choice == "3":
            read_note(notes)
        elif choice == "4":
            edit_note(notes)
        elif choice == "5":
            delete_note(notes)
        elif choice == "6":
            search_notes(notes)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again!")


if __name__ == "__main__":
    main()
