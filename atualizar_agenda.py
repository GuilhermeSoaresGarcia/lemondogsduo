import base64
import os
import sys
import tkinter as tk
from tkinter import messagebox
import requests
import os
import sys

root = tk.Tk()
base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
icon_path = os.path.join(base_path, "schedule.png")
if os.path.exists(icon_path):
    root.iconphoto(False, tk.PhotoImage(file=icon_path))


GITHUB_TOKEN = os.environ.get("AGENDA_GITHUB_TOKEN")
REPO_OWNER = "GuilhermeSoaresGarcia"
REPO_NAME = "lemondogsduo"
FILE_PATH = "agenda.md"
BRANCH = "main"

API_URL = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/contents/{FILE_PATH}"
HEADERS = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github.v3+json",
}

current_file_sha = None


def load_agenda():
    global current_file_sha
    try:
        response = requests.get(
            API_URL, headers=HEADERS, params={"ref": BRANCH}
        )
        response.raise_for_status()
        data = response.json()

        current_file_sha = data["sha"]
        content = base64.b64decode(data["content"]).decode("utf-8")

        text_area.delete("1.0", tk.END)
        text_area.insert("1.0", content)
    except Exception as e:
        messagebox.showerror("Erro", f"Não foi possível carregar a agenda:\n{e}")


def save_agenda():
    global current_file_sha
    new_content = text_area.get("1.0", tk.END).strip() + "\n"
    encoded_content = base64.b64encode(new_content.encode("utf-8")).decode(
        "utf-8"
    )

    payload = {
        "message": "Atualizando agenda via app",
        "content": encoded_content,
        "sha": current_file_sha,
        "branch": BRANCH,
    }

    try:
        save_btn.config(state=tk.DISABLED, text="Salvando...")
        root.update()

        response = requests.put(API_URL, headers=HEADERS, json=payload)
        response.raise_for_status()

        # Update SHA in case she saves a second time without closing
        current_file_sha = response.json()["content"]["sha"]
        messagebox.showinfo(
            "Sucesso!",
            "Agenda atualizada! O site será atualizado em cerca de 1 minuto.",
        )
    except Exception as e:
        messagebox.showerror("Erro", f"Falha ao salvar:\n{e}")
    finally:
        save_btn.config(state=tk.NORMAL, text="Salvar e Atualizar Site")


# --- UI SETUP ---
root.title("Editor de Agenda - Lemon Dogs Duo")
root.geometry("500x400")
root.configure(padx=15, pady=15)

base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
icon_path = os.path.join(base_path, "schedule.png")
if os.path.exists(icon_path):
    root.iconphoto(False, tk.PhotoImage(file=icon_path))

label = tk.Label(
    root, text="Edite as datas abaixo e clique em Salvar:", font=("Arial", 11)
)
label.pack(anchor="w", pady=(0, 8))

text_area = tk.Text(root, font=("Consolas", 12), wrap=tk.WORD, height=12)
text_area.pack(fill=tk.BOTH, expand=True, pady=(0, 12))

save_btn = tk.Button(
    root,
    text="Salvar e Atualizar Site",
    font=("Arial", 12, "bold"),
    bg="#2ea44f",
    fg="white",
    padx=10,
    pady=8,
    command=save_agenda,
)
save_btn.pack(fill=tk.X)

# Load current agenda on startup
root.after(100, load_agenda)
root.mainloop()
