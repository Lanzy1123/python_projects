```markdown
📝 CLI To-Do List (Python)

A simple command-line To-Do List application built in Python. It allows users to "add", "view", 'remove', and 'save tasks' using a clean text-based interface. Tasks persist between sessions using a JSON file.

---

🚀 Features

- Add new tasks  
- View current tasks  
- Remove completed tasks  
- Data saved to `todo.json`  
- Works offline  
- Simple, lightweight & beginner-friendly

---

🧰 Requirements

- Python 3.x
- colorama liabrary
- os & json liabraries

---

📦 Installation

1. Clone or download the repo  
2. Run the app:

```bash
python todo.py
```

---

🛠 How It Works

- Tasks are stored in a JSON file (`todo.json`)
- You interact with the app through a simple text-based menu
- App loads your previous tasks every time you run it

---

✍️ Sample Usage

```bash
[1] View Tasks  
[2] Add Task  
[3] Remove Task  
[4] Exit  
> 2  
Enter new task: Submit chemistry assignment  
```

---

📁 File Structure

todo.py         # Main app script  
todo.json       # Data file to store tasks  
README.md       # App documentation  

---

🙌 Credits

Built by Lanzy
Inspired by beginner Python CLI projects.