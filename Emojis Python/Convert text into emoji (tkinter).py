import customtkinter
import emoji
import tkinter as tk # Importamos o tkinter padrão para usar StringVar

# Configuração da aparência
customtkinter.set_appearance_mode("System")
customtkinter.set_default_color_theme("blue")

class App(customtkinter.CTk):

    def __init__(self):
        super().__init__()

        # --- Configuração da Janela ---
        self.title("Conversor de Texto para Emoji 🐍")
        self.geometry("500x380")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure((0, 1, 2, 3), weight=1)

        # --- Variável para o Resultado ---
        # Usamos uma StringVar para gerenciar o texto do resultado de forma robusta
        self.result_text_var = tk.StringVar(value="Resultado:")

        # --- Título ---
        self.title_label = customtkinter.CTkLabel(
            self,
            text="Emoji Converter",
            font=customtkinter.CTkFont(size=24, weight="bold"),
            text_color="#FF4500"
        )
        self.title_label.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="s")

        # --- Campo de Entrada de Texto ---
        self.input_entry = customtkinter.CTkEntry(
            self,
            placeholder_text="Digite seu texto e aliases (ex: :smile:)",
            width=400,
            height=35
        )
        self.input_entry.grid(row=1, column=0, padx=20, pady=10, sticky="n")

        # --- Botão de Conversão ---
        self.convert_button = customtkinter.CTkButton(
            self,
            text="Converter para Emoji 🌟",
            command=self.convert_text,
            fg_color="#3CB371",
            hover_color="#2E8B57"
        )
        self.convert_button.grid(row=2, column=0, padx=20, pady=(0, 10), sticky="n")

        # --- Área de Saída de Resultado (Usa a StringVar) ---
        self.result_label = customtkinter.CTkLabel(
            self,
            textvariable=self.result_text_var, # Define a variável de texto
            font=customtkinter.CTkFont(size=24), # Aumentamos o tamanho para o emoji ficar visível
            justify="center",
            text_color="darkblue",
            wraplength=450
        )
        self.result_label.grid(row=3, column=0, padx=20, pady=(10, 20), sticky="n")


    def text_to_emoji(self, text):
        """Função de conversão que usa a biblioteca emoji."""
        return emoji.emojize(text, language="alias")

    def convert_text(self):
        """Função chamada ao pressionar o botão."""
        input_text = self.input_entry.get()
        
        if not input_text:
             self.result_text_var.set("Resultado: Por favor, insira algum texto.")
             self.result_label.configure(text_color="red")
             return

        converted_text = self.text_to_emoji(input_text)
        
        # Define o novo valor da StringVar. Isso força a atualização e deve exibir o emoji.
        self.result_text_var.set(f"Resultado: {converted_text}")
        self.result_label.configure(text_color="purple")


if __name__ == "__main__":
    app = App()
    app.mainloop()