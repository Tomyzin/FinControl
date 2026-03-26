import customtkinter as ctk
from tkinter import messagebox
from backend import salvar_historico, gerar_word

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class SistemaDespesas(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("FinControl")
        self.geometry("900x600")
        self.configure(fg_color="#121212")

        self.container = ctk.CTkFrame(self, fg_color="#121212")
        self.container.pack(fill="both", expand=True)

        self.matriz = []
        self.qtd_salas = 0

        self.mostrar_tela1()
        
    def limpar_tela(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    def mostrar_tela1(self):
        self.limpar_tela()

        titulo = ctk.CTkLabel(
            self.container,
            text="FinControl",
            font=("Arial", 24, "bold")
        )
        titulo.pack(pady=(30, 0))
        
        subtitulo = ctk.CTkLabel(
            self.container,
            text="Automated Finance Sheet",
            font=("Arial", 16, "bold")
        )
        subtitulo.pack(pady=(10, 15))
        
        paragrafo = ctk.CTkLabel(
            self.container,
            text="Digite a seguir a quantidade de salas comerciais que sua empresa tem:",
            font=("Arial", 12)
        )
        paragrafo.pack(pady=(10, 15))

        self.entry_qtd = ctk.CTkEntry(
            self.container,
            placeholder_text="Digite aqui",
            width=150
        )
        self.entry_qtd.pack(pady=10)

        btn = ctk.CTkButton(
            self.container,
            text="Confirmar",
            command=self.criar_campos_salas,
            fg_color="#2d3542",
            hover_color="#212730",
            corner_radius=10
        )
        btn.pack(pady=10)

        self.frame_salas = ctk.CTkScrollableFrame(
            self.container,
            width=700,
            height=300
        )
        self.frame_salas.pack(pady=10)

    def criar_campos_salas(self):
        try:
            self.qtd_salas = int(self.entry_qtd.get())
        except:
            messagebox.showerror("Erro", "Digite um número válido!")
            return

        for widget in self.frame_salas.winfo_children():
            widget.destroy()

        self.entries_salas = []

        for i in range(self.qtd_salas):
            label = ctk.CTkLabel(self.frame_salas, text=f"Sala {i+1}")
            label.pack(pady=(10, 0))

            nome = ctk.CTkEntry(self.frame_salas, placeholder_text="Nome")
            nome.pack()

            aluguel = ctk.CTkEntry(self.frame_salas, placeholder_text="Aluguel")
            aluguel.pack()

            iptu = ctk.CTkEntry(self.frame_salas, placeholder_text="IPTU")
            iptu.pack()

            cpfl = ctk.CTkEntry(self.frame_salas, placeholder_text="CPFL")
            cpfl.pack()

            self.entries_salas.append((nome, aluguel, iptu, cpfl))

        btn_prox = ctk.CTkButton(
            self.frame_salas,
            text="Próxima Etapa",
            command=self.salvar_salas,
            fg_color="#36663c",
            hover_color="#1b331e",
            corner_radius=10
        )
        btn_prox.pack(pady=20)

    def salvar_salas(self):
        self.matriz = []

        try:
            for entry in self.entries_salas:
                nome = entry[0].get()
                aluguel = float(entry[1].get())
                iptu = float(entry[2].get())
                cpfl = float(entry[3].get())

                self.matriz.append([nome, aluguel, iptu, cpfl, 0, 0, 0, 0])
        except:
            messagebox.showerror("Erro", "Preencha todos os campos corretamente!")
            return

        self.mostrar_tela2()

    def mostrar_tela2(self):
        self.limpar_tela()

        titulo = ctk.CTkLabel(
            self.container,
            text="FinControl",
            font=("Arial", 24, "bold")
        )
        titulo.pack(pady=(30, 0))
        
        subtitulo = ctk.CTkLabel(
            self.container,
            text="Automated Finance Sheet",
            font=("Arial", 16, "bold")
        )
        subtitulo.pack(pady=(10, 15))
        
        paragrafo = ctk.CTkLabel(
            self.container,
            text="Digite a seguir as despesas que sao compartilhadas:",
            font=("Arial", 12)
        )
        paragrafo.pack(pady=(10, 15))

        self.entry_agua = ctk.CTkEntry(self.container, placeholder_text="Total Água", width=150)
        self.entry_agua.pack(pady=5)

        self.entry_limpeza = ctk.CTkEntry(self.container, placeholder_text="Total Limpeza", width=150)
        self.entry_limpeza.pack(pady=5)

        self.entry_faxineira = ctk.CTkEntry(self.container, placeholder_text="Total Adriana", width=150)
        self.entry_faxineira.pack(pady=5)

        self.entry_faxineiro = ctk.CTkEntry(self.container, placeholder_text="Total Severino", width=150)
        self.entry_faxineiro.pack(pady=5)

        btn = ctk.CTkButton(
            self.container,
            text="Próxima Etapa",
            command=self.salvar_despesas,
            fg_color="#36663c",
            hover_color="#1b331e",
            corner_radius=10
        )
        btn.pack(pady=20)

    def salvar_despesas(self):
        try:
            agua = float(self.entry_agua.get())
            limpeza = float(self.entry_limpeza.get())
            faxineira = float(self.entry_faxineira.get())
            faxineiro = float(self.entry_faxineiro.get())
        except:
            messagebox.showerror("Erro", "Digite valores válidos!")
            return

        qtd = len(self.matriz)

        for linha in self.matriz:
            linha[4] = agua / qtd
            linha[5] = limpeza / qtd
            linha[6] = faxineira / qtd
            linha[7] = faxineiro / qtd

        self.mostrar_tela3()

    def mostrar_tela3(self):
        self.limpar_tela()

        titulo = ctk.CTkLabel(
            self.container,
            text="FinControl",
            font=("Arial", 24, "bold")
        )
        titulo.pack(pady=(30, 0))
        
        subtitulo = ctk.CTkLabel(
            self.container,
            text="Automated Finance Sheet",
            font=("Arial", 16, "bold")
        )
        subtitulo.pack(pady=(10, 15))
        
        paragrafo = ctk.CTkLabel(
            self.container,
            text="Digite a seguir Mês/Ano (Ex: Fevereiro/2026):",
            font=("Arial", 12)
        )
        paragrafo.pack(pady=(10, 15))

        self.entry_mes = ctk.CTkEntry(
            self.container,
            placeholder_text="Digite aqui",
            width=250
        )
        self.entry_mes.pack(pady=10)

        btn = ctk.CTkButton(
            self.container,
            text="Gerar Arquivo",
            command=self.finalizar,
            fg_color="#2d3542",
            hover_color="#212730",
            corner_radius=10,
            height=40
        )
        btn.pack(pady=20)

    def finalizar(self):
        mes = self.entry_mes.get()

        if mes == "":
            messagebox.showerror("Erro", "Digite o mês!")
            return

        try:
            salvar_historico(self.matriz, mes)
            gerar_word(self.matriz, mes)

            messagebox.showinfo("Sucesso", "Arquivo gerado com sucesso!")
        except Exception as e:
            messagebox.showerror("Erro", f"Ocorreu um erro:\n{e}")


if __name__ == "__main__":
    app = SistemaDespesas()
    app.mainloop()