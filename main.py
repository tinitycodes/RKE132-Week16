import requests
import tkinter as tk

API_URL = "https://official-joke-api.appspot.com/random_joke"

def fetch_jokes():
    response = requests.get(API_URL)
    data = response.json()
    print(data)
    return data


class JokeApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Joke App")
        self.geometry("500x250")

        self.text_var = tk.StringVar(value="Click the button to get a joke :)")

        tk.Label(
            self,
            text="Random Joke"
        ).pack()

        tk.Label(
            self,
            textvariable=self.text_var
        ).pack()

        tk.Button(
            self,
            text="Get a joke",
            command=self.on_get_joke
        ).pack()

    def on_get_joke(self):
        joke = fetch_jokes()
        joke_text = f"{joke['setup']} \n\n {joke['punchline']}"
        self.text_var.set(joke_text)


app = JokeApp()

app.mainloop()