# QuickNote

A lightweight command-line note management application written in Python. QuickNote allows users to create, view, edit, delete, and search notes, with automatic JSON-based data persistence.

## Features

- Create notes with unique IDs.
- List all saved notes.
- Read individual notes.
- Edit existing notes.
- Delete notes with confirmation.
- Search notes by title or content.
- Automatically save notes to a JSON file.
- Validate user input and handle invalid data.

## Requirements

- Python 3.8 or newer.

No external dependencies required.

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd QuickNote
```

## Usage

Run the application:

```bash
python3 main.py
```

Follow the interactive menu to manage your notes.

## Data Storage

Notes are stored locally in `notes.json`, which is automatically created when the first note is saved.

Each note contains:

- `id` — unique note identifier.
- `title` — note title.
- `content` — note content.
- `created_at` — creation timestamp.
- `updated_at` — last modification timestamp.

## Project Structure

```text
QuickNote/
├── main.py
├── README.md
└── .gitignore
```

## License

This project is open-source and available under the MIT License.
