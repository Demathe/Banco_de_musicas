
import tkinter as tk
from tkinter import ttk, messagebox
from funcoes import pesquisar_musicas, buscar_musica_por_id

# ==========================================
# 1. CORES DO MUSICBASE
# ==========================================

ROXO_ESCURO = "#171326"
ROXO = "#35245C"
ROXO_CARTAO = "#241B3A"
DOURADO = "#B99A55"
LILAS = "#D8C8FF"
BRANCO = "#F5F3FF"
CINZA = "#A9A3B8"


# ==========================================
# 2. JANELA PRINCIPAL
# ==========================================

janela = tk.Tk()

janela.title("MusicBase")
janela.geometry("1000x600")
janela.minsize(800, 500)
janela.configure(bg=ROXO_ESCURO)


# ==========================================
# 3. ESTILOS
# ==========================================

estilo = ttk.Style()
estilo.theme_use("clam")

estilo.configure(
    "Pesquisa.TEntry",
    padding=12,
    fieldbackground=ROXO,
    foreground=BRANCO,
    insertcolor=BRANCO,
    font=("Arial", 12)
)

estilo.configure(
    "Pesquisa.TButton",
    padding=12,
    background=DOURADO,
    foreground=ROXO_ESCURO,
    font=("Arial", 11, "bold")
)

estilo.map(
    "Pesquisa.TButton",
    background=[("active", "#D4B875")]
)


# ==========================================
# 4. FUNÇÃO DE CARTÃO ARREDONDADO
# ==========================================

def retangulo_arredondado(canvas, x1, y1, x2, y2, raio, cor):

    pontos = [
        x1 + raio, y1,
        x2 - raio, y1,
        x2, y1,
        x2, y1 + raio,
        x2, y2 - raio,
        x2, y2,
        x2 - raio, y2,
        x1 + raio, y2,
        x1, y2,
        x1, y2 - raio,
        x1, y1 + raio,
        x1, y1
    ]

    canvas.create_polygon(
        pontos,
        smooth=True,
        splinesteps=36,
        fill=cor,
        outline=cor
    )


# ==========================================
# 5. FUNÇÕES DAS TELAS
# ==========================================

def limpar_conteudo():

    for elemento in conteudo.winfo_children():
        elemento.destroy()


def mostrar_tela(nome_tela):

    limpar_conteudo()

    if nome_tela == "inicio":
        tela_inicio()

    elif nome_tela == "pesquisar":
        tela_pesquisar()

    elif nome_tela == "top10":
        tela_top10()

    elif nome_tela == "surpreenda":
        tela_surpreenda()


# ==========================================
# 6. TELA INICIAL
# ==========================================

def tela_inicio():

    titulo = tk.Label(
        conteudo,
        text="Bem-vindo ao MusicBase",
        font=("Arial", 25, "bold"),
        fg=BRANCO,
        bg=ROXO_ESCURO
    )

    titulo.pack(anchor="w", pady=(45, 10))

    descricao = tk.Label(
        conteudo,
        text="Explore músicas, artistas e suas histórias.",
        font=("Arial", 12),
        fg=CINZA,
        bg=ROXO_ESCURO
    )

    descricao.pack(anchor="w", pady=(0, 25))

    destaque = tk.Canvas(
        conteudo,
        width=600,
        height=180,
        bg=ROXO_ESCURO,
        highlightthickness=0
    )

    destaque.pack(anchor="w")

    retangulo_arredondado(
        destaque,
        5, 5, 580, 165,
        25,
        ROXO_CARTAO
    )

    destaque.create_text(
        35, 55,
        text="Sua biblioteca musical",
        anchor="w",
        fill=DOURADO,
        font=("Arial", 17, "bold")
    )

    destaque.create_text(
        35, 95,
        text="Descubra músicas e conheça as histórias por trás delas.",
        anchor="w",
        fill=BRANCO,
        font=("Arial", 11)
    )


# ==========================================
# 7. TELA DE PESQUISA
# ==========================================

def pesquisar():

    termo = entrada_pesquisa.get().strip()

    if not termo:
        messagebox.showwarning(
            "Atenção",
            "Digite algo para pesquisar!"
        )
        return

    for elemento in area_resultados.winfo_children():
        elemento.destroy()

    resultados = pesquisar_musicas(termo)

    if not resultados:
        tk.Label(
            area_resultados,
            text="Nenhuma música encontrada.",
            font=("Arial", 12),
            fg=CINZA,
            bg=ROXO_ESCURO
        ).pack(anchor="w")

        return

    for musica in resultados:

        botao = tk.Button(
            area_resultados,
            text=f"{musica['musica']}  •  {musica['artista']}  —  {musica['album']}",
            font=("Arial", 11, "bold"),
            fg=BRANCO,
            bg=ROXO_CARTAO,
            activebackground=ROXO,
            activeforeground=DOURADO,
            relief="flat",
            anchor="w",
            padx=20,
            pady=15,
            cursor="hand2",
            command=lambda id_musica=musica["id"]:
                mostrar_detalhes(id_musica)
        )

        botao.pack(fill="x", pady=5)

def mostrar_detalhes(musica_id):

    musica = buscar_musica_por_id(musica_id)

    if musica is None:
        messagebox.showerror(
            "Erro",
            "Não foi possível encontrar essa música."
        )
        return

    limpar_conteudo()

    # Botão voltar
    tk.Button(
        conteudo,
        text="← Voltar para pesquisa",
        font=("Arial", 10),
        fg=LILAS,
        bg=ROXO_ESCURO,
        activebackground=ROXO,
        activeforeground=DOURADO,
        relief="flat",
        cursor="hand2",
        command=lambda: mostrar_tela("pesquisar")
    ).pack(anchor="w", pady=(10, 20))

    # Nome da música
    tk.Label(
        conteudo,
        text=musica["musica"],
        font=("Arial", 25, "bold"),
        fg=BRANCO,
        bg=ROXO_ESCURO
    ).pack(anchor="w")

    # Artista
    tk.Label(
        conteudo,
        text=f"{musica['artista']}  •  {musica['album']}",
        font=("Arial", 12),
        fg=DOURADO,
        bg=ROXO_ESCURO
    ).pack(anchor="w", pady=(5, 5))

    # Ano do álbum
    ano = musica["ano"] or "Ano não informado"

    tk.Label(
        conteudo,
        text=str(ano),
        font=("Arial", 10),
        fg=CINZA,
        bg=ROXO_ESCURO
    ).pack(anchor="w", pady=(0, 20))

    # Área de informações
    informacoes = [
        ("Letra da música", musica["letra"]),
        ("Significado", musica["sig"]),
        ("História da música", musica["hist"]),
        ("Contexto do álbum", musica["contexto"])
    ]

    for titulo, texto in informacoes:

        tk.Label(
            conteudo,
            text=titulo,
            font=("Arial", 15, "bold"),
            fg=LILAS,
            bg=ROXO_ESCURO
        ).pack(anchor="w", pady=(12, 5))

        campo = tk.Text(
            conteudo,
            height=5,
            wrap="word",
            font=("Arial", 11),
            fg=BRANCO,
            bg=ROXO_CARTAO,
            relief="flat",
            padx=12,
            pady=10
        )

        campo.pack(fill="x")

        campo.insert(
            "1.0",
            texto or "Informação ainda não cadastrada."
        )

        campo.config(state="disabled")
        
def tela_pesquisar():

    titulo = tk.Label(
        conteudo,
        text="Pesquisar",
        font=("Arial", 25, "bold"),
        fg=BRANCO,
        bg=ROXO_ESCURO
    )

    titulo.pack(anchor="w", pady=(45, 20))

    cartao = tk.Canvas(
        conteudo,
        width=600,
        height=230,
        bg=ROXO_ESCURO,
        highlightthickness=0
    )

    cartao.pack(anchor="w", pady=15)

    retangulo_arredondado(
        cartao,
        5, 5, 580, 215,
        25,
        ROXO_CARTAO
    )

    cartao.create_line(
        35, 35, 75, 35,
        fill=DOURADO,
        width=4
    )

    texto = tk.Label(
        cartao,
        text="O que você está procurando?",
        font=("Arial", 15, "bold"),
        fg=BRANCO,
        bg=ROXO_CARTAO
    )

    cartao.create_window(
        35, 75,
        window=texto,
        anchor="w"
    )

    global entrada_pesquisa

    entrada_pesquisa = ttk.Entry(
        cartao,
        width=42,
        style="Pesquisa.TEntry"
    )

    cartao.create_window(
        35, 130,
        window=entrada_pesquisa,
        anchor="w"
    )

    botao = ttk.Button(
        cartao,
        text="Pesquisar",
        style="Pesquisa.TButton",
        command=pesquisar
    )

    cartao.create_window(
        35, 180,
        window=botao,
        anchor="w"
    )

    global area_resultados

    area_resultados = tk.Frame(
        conteudo,
        bg=ROXO_ESCURO
    )

    area_resultados.pack(
        fill="both",
        expand=True,
        anchor="w",
        pady=15
    )

# ==========================================
# 8. TELA TOP 10
# ==========================================

def tela_top10():

    titulo = tk.Label(
        conteudo,
        text="Top 10 músicas",
        font=("Arial", 25, "bold"),
        fg=BRANCO,
        bg=ROXO_ESCURO
    )

    titulo.pack(anchor="w", pady=(45, 15))

    descricao = tk.Label(
        conteudo,
        text="As músicas mais populares da MusicBase aparecerão aqui.",
        font=("Arial", 12),
        fg=CINZA,
        bg=ROXO_ESCURO
    )

    descricao.pack(anchor="w")


# ==========================================
# 9. TELA SURPREENDA-ME
# ==========================================

def tela_surpreenda():

    titulo = tk.Label(
        conteudo,
        text="Surpreenda-me",
        font=("Arial", 25, "bold"),
        fg=BRANCO,
        bg=ROXO_ESCURO
    )

    titulo.pack(anchor="w", pady=(45, 15))

    descricao = tk.Label(
        conteudo,
        text="Descubra uma música aleatória da nossa biblioteca.",
        font=("Arial", 12),
        fg=CINZA,
        bg=ROXO_ESCURO
    )

    descricao.pack(anchor="w")


# ==========================================
# 10. ESTRUTURA PRINCIPAL
# ==========================================

estrutura = tk.Frame(
    janela,
    bg=ROXO_ESCURO
)

estrutura.pack(
    fill="both",
    expand=True
)


# ==========================================
# 11. MENU LATERAL
# ==========================================

menu = tk.Frame(
    estrutura,
    bg=ROXO,
    width=220
)

menu.pack(
    side="left",
    fill="y"
)

menu.pack_propagate(False)


logo = tk.Label(
    menu,
    text="MusicBase",
    font=("Arial", 23, "bold"),
    fg=DOURADO,
    bg=ROXO
)

logo.pack(pady=(35, 45))



# ==========================================
# 12. BOTÕES DO MENU
# ==========================================

tela_atual = "inicio"

botoes_menu = {}


def selecionar_tela(nome_tela):

    global tela_atual

    tela_atual = nome_tela

    mostrar_tela(nome_tela)

    # Atualizar aparência dos botões
    for nome, botao in botoes_menu.items():

        if nome == tela_atual:

            botao.configure(
                bg="#513A7A",
                fg=DOURADO,
                activebackground="#513A7A"
            )

        else:

            botao.configure(
                bg=ROXO,
                fg=BRANCO,
                activebackground=DOURADO
            )


def criar_botao_menu(texto, nome_tela):

    botao = tk.Button(
        menu,
        text=texto,
        font=("Arial", 12),
        fg=BRANCO,
        bg=ROXO,
        activebackground=DOURADO,
        activeforeground=ROXO_ESCURO,
        relief="flat",
        anchor="w",
        padx=25,
        pady=14,
        cursor="hand2",
        command=lambda: selecionar_tela(nome_tela)
    )

    botao.pack(
        fill="x",
        padx=12,
        pady=4
    )

    botoes_menu[nome_tela] = botao


criar_botao_menu("⌂  Início", "inicio")
criar_botao_menu("⌕  Pesquisar", "pesquisar")
criar_botao_menu("★  Top 10", "top10")
criar_botao_menu("♫  Surpreenda-me", "surpreenda")

# ==========================================
# 13. ÁREA DE CONTEÚDO
# ==========================================

conteudo = tk.Frame(
    estrutura,
    bg=ROXO_ESCURO
)

conteudo.pack(
    side="left",
    fill="both",
    expand=True,
    padx=45,
    pady=35
)


# ABRIR A TELA INICIAL

selecionar_tela("inicio")


# ==========================================
# 14. INICIAR A INTERFACE
# ==========================================

janela.mainloop()
