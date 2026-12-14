import tkinter as tk
import copy
from pathlib import Path
import sys

if getattr(sys, "frozen", False):
    # Executando pelo .exe
    pasta_imagem = Path(sys._MEIPASS) / "features" / "images"
else:
    # Executando pelo Python
    pasta_jogo = Path(__file__).resolve().parent
    pasta_python_adventure = pasta_jogo.parent
    pasta_imagem = pasta_python_adventure / "features" / "images"


inimigos = {
    "for": {
        "vida": 30,
        "dano": 10,
        "xp": 1,
        "gold": 1
    },
    "while": {
        "vida": 50,
        "dano": 12,
        "xp": 1,
        "gold": 2
    },
    "if": {
        "vida": 80,
        "dano": 17,
        "xp": 1,
        "gold": 2
    },
    "dictionary": {
        "vida": 130,
        "dano": 25,
        "xp": 1,
        "gold": 3
    },
    "function": {
        "vida": 200,
        "dano": 30,
        "xp": 5,
        "gold": 5
    }
}
inventario = {
    "item_Ataque": {"ataque": 0}, 
    "item_Defesa": {"defesa": 0}
}
inimigos_copia = copy.deepcopy(inimigos)
sequencia = list(inimigos.keys())
indice = 0
inimigo_da_vez = sequencia[indice]
vitoria = 0
print(inimigo_da_vez)
dano_recebido = 0
jogador = {
    "Vida": 100,
    "Dano": 10,
    "xp": 0,
    "gold": 0
}
nome_do_personagem = ""
vida_maxima_jogador = jogador["Vida"]

## loja
espadas =  {
    "Nada": {},

    "Espada de Ferro": {
        "dano": 5,
        "custo": 2
    },
    "Espada de Diamante": {
        "dano": 10,
        "custo": 5
    },
    "Espada de Input":{
        "dano": 25,
        "custo": 10
    },

    "Nada_fim": {},
} 

armaduras = {
    "Nada": {},

    "Armadura de Ferro": {
        "defesa": 5,
        "custo": 2
    },
    "Armadura de Diamante": {
        "defesa": 10,
        "custo": 5
    },
    "Armadura de Tupla":{
        "defesa": 20,
        "custo": 10
    },
    
    "Nada_fim": {},
} 
##Data espada
sequencia_espada_inventario = list(espadas.keys())
sequencia_espada = list(espadas.keys())
indice_espada = 1
indice_espada_inventario = 0
espada_atual_loja = sequencia_espada[indice_espada]
espada_atual_inventario = sequencia_espada_inventario[indice_espada_inventario]

##Data armadura
indice_armadura = 1
indice_armadura_inventario = 0
sequencia_armadura_inventario = list(armaduras.keys())
sequencia_armadura = list(armaduras.keys())
armadura_atual_loja = sequencia_armadura[indice_armadura]
armadura_atual_inventario = sequencia_espada_inventario[indice_armadura_inventario]

## Copias
inimigos_copia = copy.deepcopy(inimigos)
inventario_copia = copy.deepcopy(inventario)
jogador_copia = copy.deepcopy(jogador)
espadas_copia = copy.deepcopy(espadas)
armaduras_copia = copy.deepcopy(armaduras)

vida_maxima_copia = jogador["Vida"]


## Parte vitor
def inimigo_derrotado():
    global indice
    global inimigo_da_vez
    indice += 1
    if indice < len(sequencia):
        inimigo_da_vez = sequencia[indice]
        print(f"Proximo inimigo é {inimigo_da_vez}")

        texto_nome_inimigo.config(
        text=f"O inimigo é {inimigo_da_vez}!")
        atualizar_barra_de_vida_inimigo()
    else:
        True


## Seguinte, só duas pessoas sabiam como mexer nisso, eu e deus.
# Agora só deus sabe, pfv n mexe kkk    
## evitar mexer nessa funcao de batalha enqunato ela funciona 0v0 
def botao_combate_batalha():

    global indice
    global inimigos
    global sequencia
    global inimigo_da_vez
    global jogador
    inimigo_da_vez = sequencia[indice]
    dano_recebido = inimigos[inimigo_da_vez]["dano"] - inventario['item_Defesa']['defesa']
    if dano_recebido <= 0:
        dano_recebido = 0
    atualizar_barra_de_vida_inimigo()
    inimigos[inimigo_da_vez]["vida"] -= jogador["Dano"]
    print(f"A vida do inimigo é: {inimigos[inimigo_da_vez]["vida"]}")
    atualizar_barra_de_vida_inimigo()
    if inimigos[inimigo_da_vez]["vida"] <= 0:
        if inimigo_da_vez == "function":
            tela_batalha.pack_forget()
            tela_ganhar_jogo.pack(fill = "both", expand = True)
            tela_ganhar_jogo.pack_propagate(False)
            texto_vitoria.config(text=f"Parabéns! {nome_do_personagem}\n Você zerou Python Adventure")
            return
        tela_batalha.pack_forget()
        tela_ganhar.pack(fill = "both", expand = True)
        tela_ganhar.pack_propagate(False)
        print("inimigo derrotado")
        jogador["Vida"] = vida_maxima_jogador
        jogador["xp"] += inimigos[inimigo_da_vez]["xp"]
        jogador["gold"] += inimigos[inimigo_da_vez]["gold"]
        texto_recompensas.config(
            text = f"Suas recompensas são: \n{inimigos[inimigo_da_vez]['xp']} de XP\n {inimigos[inimigo_da_vez]['gold']} de Ouro",
        )
        print(jogador)
        atualizar_barra_de_vida_jogador()
    else:
       jogador["Vida"] -= dano_recebido
       atualizar_barra_de_vida_jogador()
       print(jogador["Vida"])
       print(f"{nome_do_personagem}, sua vida é: {jogador["Vida"]}")
       if jogador["Vida"] <= 0:
           tela_batalha.pack_forget()
           tela_perdeu.pack(fill = "both", expand = True)
           tela_perdeu.pack_propagate(False)

           inimigos = copy.deepcopy(inimigos_copia)

           indice = 0
           inimigo_da_vez = sequencia[indice]

           texto_nome_inimigo.config(
           text=f"O inimigo é {inimigo_da_vez}!"
         )

           jogador["Vida"] = vida_maxima_jogador

           atualizar_barra_de_vida_jogador()
           atualizar_barra_de_vida_inimigo()

       else:
            True

def atualizar_barra_de_vida_inimigo():
    vida_inimigo = inimigos[inimigo_da_vez]["vida"]
    vida_maxima = {
        "for": 30,
        "while": 50,
        "if": 80,
        "dictionary": 130,
        "function": 200
    }
    porcentagem = vida_inimigo / vida_maxima[inimigo_da_vez]
    largura = 500*porcentagem

    barra_de_vida_inimigo.coords(
        barra_vida_do_inimigo_retangulo,
        0,0,
        largura,35
)
    if porcentagem > 0.5:
        cor = "green"
    elif porcentagem > 0.25:
        cor = "yellow"
    else:
        cor = "red"

    barra_de_vida_inimigo.itemconfig(barra_vida_do_inimigo_retangulo, fill=cor)

def atualizar_barra_de_vida_jogador():
    vida_jogador = jogador["Vida"]
    porcentagem = jogador["Vida"]/vida_maxima_jogador
    largura = 500*porcentagem

    barra_de_vida_jogador.coords(
    barra_vida_joador_retangulo,
    0,0,
    largura, 33
    )
    if porcentagem > 0.5:
        cor = "green"
    elif porcentagem > 0.25:
        cor = "yellow"
    else:
        cor = "red" 
    barra_de_vida_jogador.itemconfig(barra_vida_joador_retangulo, fill=cor)

def botao_melhorar_vida():
    global jogador
    global vida_maxima_jogador
    if jogador["xp"] >= 2:
        jogador['Vida'] += 5
        jogador['xp'] -= 2
        vida_maxima_jogador = jogador["Vida"]
        texto_status.configure(text = f"STATUS:\nNome:{nome_do_personagem}\nVida:{jogador["Vida"]}\nDano:{jogador["Dano"]}\nXp:{jogador["xp"]}\nOuro:{jogador["gold"]}",)

def botao_melhorar_dano():
    global jogador
    if jogador["xp"] >= 2:
        jogador['Dano'] += 5
        jogador['xp'] -= 2
        texto_status.configure(text = f"STATUS:\nNome:{nome_do_personagem}\nVida:{jogador["Vida"]}\nDano:{jogador["Dano"]}\nXp:{jogador["xp"]}\nOuro:{jogador["gold"]}",)


## minha parte
def botao_comprar_espada():
    global espada_atual_loja
    global indice_espada
    global sequencia_espada
    global jogador
    global sequencia_espada_inventario
    global indice_espada_inventario
    global espada_atual_inventario
    atualizar_imagem_espada()
    if espada_atual_loja == 'Espada de Ferro':
        if jogador["gold"] >= espadas["Espada de Ferro"]["custo"]:
            inventario["item_Ataque"] = espadas['Espada de Ferro']
            print("item comprado")
            jogador["Dano"] += inventario["item_Ataque"]["dano"]
            indice_espada += 1
            indice_espada_inventario +=1
            espada_atual_loja = sequencia_espada[indice_espada]
            espada_atual_inventario = sequencia_espada_inventario[indice_espada_inventario]
            texto_espada.configure(text = f"{espada_atual_loja}: {espadas[espada_atual_loja]["custo"]}$",)
            print(inventario)
            jogador["gold"] -= espadas['Espada de Ferro']['custo']
            atualizar_imagem_espada()
        else:
            True
    elif espada_atual_loja == "Espada de Diamante":
        if jogador["gold"] >= espadas["Espada de Diamante"]["custo"]:
            jogador["Dano"] -= inventario["item_Ataque"]["dano"]
            inventario["item_Ataque"] = espadas["Espada de Diamante"]
            jogador["Dano"] += inventario["item_Ataque"]["dano"]
            print("item comprado")
            indice_espada += 1
            indice_espada_inventario +=1
            espada_atual_loja = sequencia_espada[indice_espada]
            espada_atual_inventario = sequencia_espada_inventario[indice_espada_inventario]
            texto_espada.configure(text = f"{espada_atual_loja}: {espadas[espada_atual_loja]["custo"]}$",)
            print(inventario)
            jogador["gold"] -= espadas['Espada de Diamante']['custo']
            atualizar_imagem_espada()
        else:
            True
    elif espada_atual_loja == "Espada de Input":
            if jogador["gold"] >= espadas["Espada de Input"]["custo"]:
                jogador["Dano"] -= inventario["item_Ataque"]["dano"]
                inventario["item_Ataque"] = espadas["Espada de Input"]
                jogador["Dano"] += inventario["item_Ataque"]["dano"]
                print("item comprado")
                indice_espada_inventario +=1
                espada_atual_inventario = sequencia_espada_inventario[indice_espada_inventario]
                texto_espada.configure(text = "Vazio",)
                print(inventario)
                jogador["gold"] -= espadas['Espada de Input']['custo']
                indice_espada += 1
                espada_atual_loja = sequencia_espada[indice_espada] 
                atualizar_imagem_espada()           
            else:
                True
    else:
        True
    
def botao_comprar_armadura():
    global armadura_atual_loja
    global indice_armadura
    global sequencia_armadura
    global indice_armadura_inventario
    global sequencia_armadura_inventario
    global armadura_atual_inventario
    atualizar_imagem_armadura()
    if armadura_atual_loja == 'Armadura de Ferro':
        if jogador["gold"] >= armaduras["Armadura de Ferro"]["custo"]:
            inventario["item_Defesa"] = armaduras["Armadura de Ferro"]
            indice_armadura += 1
            indice_armadura_inventario +=1
            armadura_atual_inventario = sequencia_armadura_inventario[indice_armadura_inventario]
            armadura_atual_loja = sequencia_armadura[indice_armadura]
            texto_armadura.configure(text = f"{armadura_atual_loja}: {armaduras[armadura_atual_loja]["custo"]}$",)
            print(inventario)
            jogador["gold"] -= armaduras['Armadura de Ferro']['custo']
            atualizar_imagem_armadura()
        else:
            True
    elif armadura_atual_loja == "Armadura de Diamante":
        if jogador["gold"] >= armaduras["Armadura de Diamante"]["custo"]:
            inventario["item_Defesa"] = armaduras["Armadura de Diamante"]
            print("item comprado")
            indice_armadura += 1
            indice_armadura_inventario +=1
            armadura_atual_inventario = sequencia_armadura_inventario[indice_armadura_inventario]
            armadura_atual_loja = sequencia_armadura[indice_armadura]
            texto_armadura.configure(text = f"{armadura_atual_loja}: {armaduras[armadura_atual_loja]["custo"]}$",)
            print(inventario)
            jogador["gold"] -= armaduras['Armadura de Diamante']['custo']
            atualizar_imagem_armadura()
        else:
            True
    elif armadura_atual_loja == "Armadura de Tupla":
            if jogador["gold"] >= armaduras["Armadura de Tupla"]["custo"]:
                inventario["item_Defesa"] = armaduras["Armadura de Tupla"]
                print("item comprado")
                indice_armadura_inventario +=1
                armadura_atual_inventario = sequencia_armadura_inventario[indice_armadura_inventario]
                armadura_atual_loja = "Nada"
                texto_armadura.configure(text = "Vazio",)
                print(inventario)
                jogador["gold"] -= armaduras['Armadura de Tupla']['custo']
                indice_armadura += 1
                armadura_atual_loja = sequencia_armadura[indice_armadura]
                atualizar_imagem_armadura()
            else:
                True
    else:
        True

def resetar_jogo():
    global inimigos, inventario, jogador
    global indice, inimigo_da_vez
    global vida_maxima_jogador
    global indice_espada, indice_espada_inventario
    global indice_armadura, indice_armadura_inventario
    global espada_atual_loja, espada_atual_inventario
    global armadura_atual_loja, armadura_atual_inventario
    global nome_do_personagem

    # Restaurar atributos
    inimigos = copy.deepcopy(inimigos_copia)
    inventario = copy.deepcopy(inventario_copia)
    jogador = copy.deepcopy(jogador_copia)

    # Restaurar vida máxima
    vida_maxima_jogador = vida_maxima_copia

    # Restaurar inimigos
    indice = 0
    inimigo_da_vez = sequencia[indice]

    # Restaurar loja de espadas
    indice_espada = 1
    indice_espada_inventario = 0
    espada_atual_loja = sequencia_espada[indice_espada]
    espada_atual_inventario = sequencia_espada_inventario[0]

    # Restaurar loja de armaduras
    indice_armadura = 1
    indice_armadura_inventario = 0
    armadura_atual_loja = sequencia_armadura[indice_armadura]
    armadura_atual_inventario = sequencia_armadura_inventario[0]

    # Restaurar nome
    nome_do_personagem = ""

    # Atualizar textos
    texto_nome_inimigo.config(
        text=f"O inimigo é {inimigo_da_vez}!"
    )

    texto_espada.config(
        text=f"{espada_atual_loja}: {espadas[espada_atual_loja]['custo']}$"
    )

    texto_armadura.config(
        text=f"{armadura_atual_loja}: {armaduras[armadura_atual_loja]['custo']}$"
    )

    texto_status.config(
        text="STATUS:\nNome:\nVida:100\nDano:10\nXp:10000\nOuro:1000"
    )

    texto_itens.config(text="Nada")

    atualizar_barra_de_vida_jogador()
    atualizar_barra_de_vida_inimigo()

def animar_gif(label, frames, indice=0, velocidade=300):
    if not frames: 
        return
    label.config(image = frames[indice])

    proximo_indice = (indice + 1 )% len(frames)

    label.after_id = label.after(
        velocidade,
        lambda: animar_gif(label, frames, proximo_indice, velocidade)
    )


## Parte Daniel
def botao_sair_ganhar():
     tela_ganhar.pack_forget()
     tela_jogo.pack(fill = "both", expand = True)
     tela_jogo.pack_propagate(False)
     inimigo_derrotado()

def botao_sair_mercado():
    tela_mercado.pack_forget()
    tela_jogo.pack(fill = "both", expand = True)
    tela_jogo.pack_propagate(False)

def botao_sair_status():
    tela_status.pack_forget()
    tela_jogo.pack(fill = "both", expand = True)
    tela_jogo.pack_propagate(False)

def botao_sair_inventario():
    tela_inventario.pack_forget()
    tela_jogo.pack(fill = "both", expand = True)
    tela_jogo.pack_propagate(False)

def botao_sair_ganhar_jogo():
    tela_ganhar_jogo.pack_forget()
    tela_inicial.pack(fill = "both", expand = True)
    tela_inicial.pack_propagate(False)  
    resetar_jogo()

def botao_enviar_nome():
    global nome_do_personagem
    nome_do_personagem = nome_personagem.get()
    print(nome_do_personagem)
    tela_nome.pack_forget()
    tela_jogo.pack(fill = "both", expand = True)
    tela_jogo.pack_propagate(False)
    nome_personagem.delete(0,tk.END)

def botao_novo_jogo():
    tela_inicial.pack_forget()
    tela_nome.pack(fill = "both", expand = True)
    tela_nome.pack_propagate(False)

def Fsair():
    janela.destroy()
    
def botao_batalha_menu():
    tela_jogo.pack_forget()
    tela_batalha.pack(fill = "both", expand = True)
    tela_batalha.pack_propagate(False)
    atualizar_barra_de_vida_inimigo()
    atualizar_barra_de_vida_jogador()
    animar_inimigo()
    animar_personagem()

def botao_mercado_menu():
    tela_jogo.pack_forget()
    tela_mercado.pack(fill = "both", expand = True)
    tela_mercado.pack_propagate(False)
    atualizar_imagem_espada()
    atualizar_imagem_armadura()

def botao_status_menu():
    tela_jogo.pack_forget()
    tela_status.pack(fill = "both", expand = True)
    tela_status.pack_propagate(False)
    texto_status.configure (text = f"STATUS:\nNome:{nome_do_personagem}\nVida:{jogador["Vida"]}\nDano:{jogador["Dano"]}\nXp:{jogador["xp"]}\nOuro:{jogador["gold"]}")
    animar_personagem_status()

def botao_inventario_menu():
    tela_jogo.pack_forget()
    tela_inventario.pack(fill = "both", expand = True)
    tela_inventario.pack_propagate(False)
    texto_itens.configure(text = f"{espada_atual_inventario}\n{armadura_atual_inventario}",)

def botao_sair_menu():
    tela_jogo.pack_forget()
    tela_inicial.pack(fill = "both", expand = True)
    tela_inicial.pack_propagate(False)   
    resetar_jogo()

def botao_sair_perdeu():
    
        tela_perdeu.pack_forget()
        tela_jogo.pack(fill = "both", expand = True)
        tela_jogo.pack_propagate(False)

        atualizar_barra_de_vida_inimigo()
        atualizar_barra_de_vida_jogador()

## Criação da janela
janela = tk.Tk()
janela.title("Python adventure")
## janela.state("zoomed") - depois tirar as aspas
janela.geometry("1350x800")
janela.configure(bg = "white")
janela.resizable(False,False)

##Menu inicial

## Tela inicial
tela_inicial = tk.Frame(
    janela,
    bg = ("#2b2b2b"),
    borderwidth = 3,
    relief = "solid"
)
tela_inicial.pack(fill = "both", expand = True)
tela_inicial.pack_propagate(False)

## quadro inicial
quadro_inicial = tk.Frame(
    tela_inicial,
    bg="#4b4b4b",
    bd = 3,
    relief="solid"
)
quadro_inicial.place(
    relwidth=0.5, relheight = 0.8,
    relx = 0.5, rely = 0.5,
    anchor="center"
)
quadro_inicial.pack_propagate(False)

##Titulo
titulo = tk.Label(
    quadro_inicial,
    text = ("Bem Vindo\n a\n Python Adventure"),
    font = ("MedievalSharp", 30, "bold"),
    bg = "#4b4b4b",
    fg = "#ccc700"
)
titulo.place(
    relwidth=0.6, relheight = 0.3,
    relx = 0.5, rely = 0.2,
    anchor="center"
)
titulo.pack_propagate(False)

## novo jogo
novo_jogo = tk.Button(
    quadro_inicial,
    text = "Novo jogo",
    font = ("Times New Roman", 20, "bold"),
    command = botao_novo_jogo,
    bg = "#045700",
    fg = "white",
    bd = 2,
    activebackground="#067e00",
    activeforeground="#FFFFFF",
    relief = "flat",
    cursor="hand2",
)
novo_jogo.place(
    relwidth=0.6, relheight = 0.2, 
    relx=0.5, rely = 0.6,
    anchor="center"
)
novo_jogo.pack_propagate(False)

## Sair
sair = tk.Button(
    quadro_inicial,
    text = "Sair",
    font = ("Times New Roman", 20, "bold"),
    command = Fsair,
    bg = "#a90b00",
    fg = "white",
    bd = 2,
    activebackground="#c60e01",
    activeforeground="#FFFFFF",
    relief = "flat",
    cursor="hand2"
)
sair.place(
    relwidth=0.6, relheight = 0.2, 
    relx=0.5, rely = 0.85,
    anchor="center"
)
sair.pack_propagate(False)
##Fim do menu


##################
##INICIO DO JOGO##
##################


##tela nome
tela_nome = tk.Frame(
    janela,
    bg = ("#2b2b2b"),
    borderwidth = 3,
    relief = "solid"
)
tela_inicial.pack(fill = "both", expand = True)
tela_inicial.pack_propagate(False)

quadro_nome = tk.Frame(
    tela_nome,
    bg="#4b4b4b",
    bd = 3,
    relief="solid"
)
quadro_nome.place(
    relwidth=0.9, relheight = 0.9,
    relx = 0.5, rely = 0.5,
    anchor="center"
)
quadro_nome.pack_propagate(False)

##texto nome personagem
texto_nome = tk.Label(
    quadro_nome,
    text = ("Como devo te chamar?"),
    font= ("times new roman", 20, "bold"),
    bg = "#4b4b4b",
    fg = "Gold",
)
texto_nome.place(
    relwidth = 0.3, relheight= 0.1,
    relx=0.5, rely=0.4,
    anchor="center"
)
##Nome do personagem 
nome_personagem = tk.Entry(
    tela_nome,
    font=("Times New Roman", 24),
    bg="#252525",
    fg="white",
    insertbackground="white",
    bd=0,
    relief="flat",
    justify="center"
)
nome_personagem.place(
    relwidth=0.4, relheight = 0.1, 
    relx=0.5, rely = 0.5,
    anchor="center"
)
nome_personagem.pack_propagate(False)

##Botão de enviar nome
enviar_nome = tk.Button(
    tela_nome,
    text = "Confirmar",
    font = ("Times New Roman", 20, "bold"),
    command = botao_enviar_nome,
    bg = "#045700",
    fg = "white",
    bd = 2,
    activebackground="#067e00",
    activeforeground="#FFFFFF",
    relief = "flat",
    cursor="hand2",
)

enviar_nome.place(
    relwidth=0.3, relheight = 0.1, 
    relx=0.5, rely = 0.7,
    anchor="center"
)
enviar_nome.pack_propagate(False)

################
## inicio Jogo##
################

## Tela do jogo
tela_jogo = tk.Frame(
    janela,
    bg = ("#2b2b2b"),
    borderwidth = 3,
    relief = "solid"
)

##quadro Menu
quadro_menu = tk.Frame(
    tela_jogo,
    bg="#4b4b4b",
    bd = 3,
    relief="solid"    
)
quadro_menu.place(
    relwidth= 0.9, relheight= 0.9,
    relx= 0.5, rely= 0.5,
    anchor="center"
)
quadro_menu.pack_propagate(False)

##Titulo do jogo
titulo_jogo = tk.Label(
    quadro_menu,
    text = ("Menu"),
    font = ("Times New Roman", 30, "bold"),
    bg = "#4b4b4b",
    fg = "Gold",
)

titulo_jogo.place(
    relwidth=0.6, relheight = 0.3, 
    relx=0.5, rely = 0.2,
    anchor="center"
)
titulo_jogo.pack_propagate(False)

##Quadro opp
quadro_opcoes = tk.Frame(
    quadro_menu,
    bg="#4b4b4b",  
)
quadro_opcoes.place(
    relwidth= 0.6, relheight= 0.6,
    relx= 0.5, rely= 0.6,
    anchor="center"
)
quadro_opcoes.pack_propagate(False)

## Batalha
batalha_menu = tk.Button(
    quadro_opcoes,
    text = "Batalha",
    font = ("Times New Roman", 20, "bold"),
    command = botao_batalha_menu,
    activebackground="#ff5315",
    activeforeground="#FFFFFF",
    bg = "#e73f02",
    fg = "white",
    bd = 2,
    relief = "flat",
    cursor="hand2"
)

batalha_menu.place(
    relwidth=1, relheight = 0.2, 
    relx=0.5, rely = 0.1,
    anchor="center"
)
batalha_menu.pack_propagate(False)

## Mercado
mercado_menu = tk.Button(
    quadro_opcoes,
    text = "Mercado",
    font = ("Times New Roman", 20, "bold"),
    command = botao_mercado_menu,
    activebackground="#96481c",
    activeforeground="#FFFFFF",
    bg = "Brown",
    fg = "white",
    bd = 2,
    relief = "flat",
    cursor="hand2"
)

mercado_menu.place(
    relwidth=1, relheight = 0.2, 
    relx=0.5, rely = 0.3,
    anchor="center"
)
mercado_menu.pack_propagate(False)

## Status
status_menu = tk.Button(
    quadro_opcoes,
    text = "Status",
    font = ("Times New Roman", 20, "bold"),
    command = botao_status_menu,
    activebackground="#4456ff",
    activeforeground="#FFFFFF",
    bg = "blue",
    fg = "white",
    bd = 2,
    relief = "flat",
    cursor="hand2"
)
status_menu.place(
    relwidth=1, relheight = 0.2, 
    relx=0.5, rely = 0.5,
    anchor="center"
)
status_menu.pack_propagate(False)


## Inventario
inventario_menu = tk.Button(
    quadro_opcoes,
    text = "Inventário",
    font = ("Times New Roman", 20, "bold"),
    command = botao_inventario_menu,
    activebackground="#ffad50",
    activeforeground="#FFFFFF",
    bg = "#fa9525",
    fg = "white",
    bd = 2,
    relief = "flat",
    cursor="hand2"
)
inventario_menu.place(
    relwidth=1, relheight = 0.2, 
    relx=0.5, rely = 0.7,
    anchor="center"
)
inventario_menu.pack_propagate(False)

## Sair
sair_menu = tk.Button(
    quadro_opcoes,
    text = "Sair",
    font = ("Times New Roman", 20, "bold"),
    command = botao_sair_menu,
    activebackground="#ff5050",
    activeforeground="#FFFFFF",
    bg = "red",
    fg = "white",
    bd = 2,
    relief = "flat",
    cursor="hand2"
)

sair_menu.place(
    relwidth=1, relheight = 0.2, 
    relx=0.5, rely = 0.9,
    anchor="center"
)
sair_menu.pack_propagate(False)


###################
##Seleção no menu##
###################
##    BATALHA    ##
###################

##BATALHA
tela_batalha = tk.Frame(
    janela,
    bg = ("#2b2b2b"),
    borderwidth = 3,
    relief = "solid"
)

quadro_batalha = tk.Frame(
    tela_batalha,
    bg="#4b4b4b",
    bd = 3,
    relief="solid"    
)
quadro_batalha.place(
    relwidth= 0.6, relheight= 0.9,
    relx= 0.5, rely= 0.5,
    anchor="center"
)
quadro_batalha.pack_propagate(False)

##inimigo da vez
texto_nome_inimigo = tk.Label(
    quadro_batalha,
    text = f"O inimigo é {inimigo_da_vez}!",
    font = ("Times New Roman", 30, "bold"),
    bg="#4b4b4b",
    fg = "Red",
)
texto_nome_inimigo.place(
    relwidth=1, relheight=0.1,
    relx=0.5, rely = 0.1,
    anchor="center"
)
texto_nome_inimigo.pack_propagate(False)

## Texto barra de vida
vida_inimigo = tk.Label(
    quadro_batalha,
    text = f"Vida do inimigo!",
    font = ("Times New Roman", 15, "bold"),
    bg = "#4b4b4b",
    fg = "white",
)
vida_inimigo.place(
    relwidth=0.2, relheight=0.1,
    relx=0.5, rely = 0.2,
    anchor="center"
)
vida_inimigo.pack_propagate(False)


######################
##Animaçãopersonagem##
######################

frame_personagem = []
i=0
while True:
    try:
        frames = tk.PhotoImage(
            file=(pasta_imagem/"protagonista.gif"),
            format=f"gif -index {i}"
        )
        frame_personagem.append(frames)
        i+=1
    except tk.TclError:
        break

label_personagem = tk.Label(
    tela_batalha,
    bg = "#2b2b2b",
)
label_personagem.place(
    relwidth=0.2, relheight=0.5,
    relx=0.1, rely=0.5,
    anchor="center"
)

def animar_personagem():
    if not frame_personagem:
        return

    if hasattr(label_personagem, "after_id"):
        label_personagem.after_cancel(label_personagem.after_id)

    animar_gif(label_personagem, frame_personagem)

## barra de vida do inimigo
barra_de_vida_inimigo = tk.Canvas(
    quadro_batalha,
    width=500,
    height=35,
    bg="#dedede",
)
barra_de_vida_inimigo.place(
    relx=0.5, rely = 0.3,
    anchor="center"
)

##fundo da barra de vida
barra_de_vida_inimigo.create_rectangle(
    0,0,
    500,35,
    fill = "Grey",
    outline = "",
)

## barra de vida atual do inimigo
barra_vida_do_inimigo_retangulo = barra_de_vida_inimigo.create_rectangle(
    0, 0, 500, 35,
    fill="green",
    outline=""
)

## Combate
combate_batalha = tk.Button(
    quadro_batalha,
    text = "Atacar!",
    font = ("Times New Roman", 20, "bold"),
    command = botao_combate_batalha,
    activebackground="#ff2c2c",
    activeforeground="White",
    bg = "#a50000",
    fg = "white",
    bd = 2,
    relief = "flat",
    cursor="hand2"
)
combate_batalha.place(
    relwidth=0.4, relheight=0.15,
    relx=0.5, rely = 0.9,
    anchor="center"
)
combate_batalha.pack_propagate(False)

##barra de vida do jogador
barra_de_vida_jogador = tk.Canvas(
    quadro_batalha,
    width = 500,
    height=35,
    bg = "#dedede"
)
barra_de_vida_jogador.place(
    relx=0.5, rely = 0.7,
    anchor="center"
)

##Fundo da barra de vida do jogador
barra_de_vida_jogador.create_rectangle(
    0,0,
    500,35,
    fill = "Grey",
    outline = "",
)

##barra de vida do jogador
barra_vida_joador_retangulo = barra_de_vida_jogador.create_rectangle(
    0, 0, 500, 35,
    fill="green",
    outline=""
)

## RECOMPENSAS
#Derrotou o inimigo
tela_ganhar = tk.Frame(
    janela,
    bg = ("#2b2b2b"),
    borderwidth = 3,
    relief = "solid"
)
quadro_ganahar = tk.Frame(
    tela_ganhar,
    bg="#4b4b4b",
    bd = 3,
    relief="solid"    
)
quadro_ganahar.place(
    relwidth= 0.9, relheight= 0.9,
    relx= 0.5, rely= 0.5,
    anchor="center"
)
quadro_ganahar.pack_propagate(False)

##texto de vitoria
texto_vitoria = tk.Label(
    quadro_ganahar,
    text = "Inimigo derrotado!",
    font = ("Times New Roman", 30, "bold"),
    bg = "#4b4b4b",
    fg = "Red",
)
texto_vitoria.place(
    relwidth=0.5, relheight=0.15,
    relx=0.5, rely=0.2,
    anchor="center"
)
texto_vitoria.pack_propagate(False)

##texto de recompensas
texto_recompensas = tk.Label(
    quadro_ganahar,
    text = f"Suas recompensas são: \n{inimigos[inimigo_da_vez]['xp']} de XP\n {inimigos[inimigo_da_vez]['gold']} de Ouro",
    font = ("Times New Roman", 30, "bold"),
    bg = "#4b4b4b",
    fg = "gold",
)
texto_recompensas.place(
    relwidth=0.5, relheight=0.2,
    relx=0.5, rely=0.5,
    anchor="center"
)
texto_recompensas.pack_propagate(False)

##Botao sair da batalha
Sair_ganhar = tk.Button(
    quadro_ganahar,
    text = "SAIR!",
    font = ("Times New Roman", 20, "bold"),
    command = botao_sair_ganhar,
    activebackground="#ff2525",
    activeforeground="#ffffff",
    bg = "#c50000",
    fg = "white",
    bd = 2,
    relief = "flat",
    cursor="hand2"
)
Sair_ganhar.place(
    relwidth=0.3, relheight=0.15,
    relx=0.5, rely=0.7,
    anchor="center"
)
Sair_ganhar.pack_propagate(False)

## Perdeu para o inimigo
tela_perdeu = tk.Frame(
    janela,
    bg = ("#2b2b2b"),
    borderwidth = 3,
    relief = "solid"
)

##Quadro derrota
quadro_derrota = tk.Frame(
    tela_perdeu,
    bg="#4b4b4b",
    bd = 3,
    relief="solid"    
)
quadro_derrota.place(
    relwidth= 0.9, relheight= 0.9,
    relx= 0.5, rely= 0.5,
    anchor="center"
)
quadro_derrota.pack_propagate(False)

##texto de Derrota
texto_derrota = tk.Label(
    quadro_derrota,
    font = ("Times New Roman", 30, "bold"),
    text = "Você foi derrotado :C",
    bg = "#4b4b4b",
    fg = "white",
)
texto_derrota.place(
    relwidth= 0.5, relheight= 0.2,
    relx= 0.5, rely= 0.5,
    anchor="center"
)
texto_derrota.pack_propagate(False)

## Botão de derrota, depois trocar para Rogue like
sair = tk.Button(
    quadro_derrota,
    text = "Sair",
    font = ("Times New Roman", 20, "bold"),
    command = botao_sair_perdeu,
    activebackground="#ff3434",
    activeforeground="white",
    bg = "#ac0000",
    fg = "white",
    bd = 2,
    relief = "flat",
    cursor="hand2"
)
sair.place(
    relwidth= 0.3, relheight= 0.2,
    relx= 0.5, rely= 0.7,
    anchor="center"
)
sair.pack_propagate(False)

############
##INIMIGOS##
############

frames_for = []
frames_while = []
frames_if = []
frames_dictionary = []
frames_function = []

indice_repeticao = 0

i = 0

animacoes_inimigos = {
    "for": frames_for,
    "while": frames_while,
    "if": frames_if,
    "dictionary": frames_dictionary,
    "function": frames_function   
}
i = 0
##For
while True:
    try:
        frames = tk.PhotoImage(
            file= (pasta_imagem/"for_animation.gif"),
            format=f"gif -index {i}"
        )
        frames_for.append(frames)
        i+=1
    except tk.TclError:
        break

i = 0
##While
while True:
    try:
        frames = tk.PhotoImage(
            file=(pasta_imagem/"while_animation.gif"),
            format=f"gif -index {i}"
        )
        frames_while.append(frames)
        i+=1
    except tk.TclError:
        break

i = 0
##if
while True:
    try:
        frames = tk.PhotoImage(
            file=(pasta_imagem/"if_animation.gif"),
            format=f"gif -index {i}"
        )
        frames_if.append(frames)
        i+=1
    except tk.TclError:
        break

i = 0
## dictionary
while True:
    try:
        frames = tk.PhotoImage(
            file=(pasta_imagem/"dictionary_animation.gif"),
            format=f"gif -index {i}"
        )
        frames_dictionary.append(frames)
        i+=1
    except tk.TclError:
        break

i = 0
## function
while True:
    try:
        frames = tk.PhotoImage(
            file=(pasta_imagem/"function_animation.gif"),
            format=f"gif -index {i}"
        )
        frames_function.append(frames)
        i+=1
    except tk.TclError:
        break

label_inimigo= tk.Label(
    tela_batalha, 
    bg="#2b2b2b",
)
label_inimigo.place(
    relwidth=0.2, relheight=0.5,
    relx=0.9, rely=0.5,
    anchor="center"
)

def animar_inimigo():

    frames = animacoes_inimigos.get(inimigo_da_vez)

    if not frames:
        label_inimigo.place_forget()
        return

    label_inimigo.place(
    relwidth=0.2, relheight=0.5,
    relx=0.9, rely=0.5,
    anchor="center"
    )

    if hasattr(label_inimigo, "after_id"):
        label_inimigo.after_cancel(label_inimigo.after_id)
     
    animar_gif(label_inimigo, frames)
    


###################
##Seleção no menu##
###################
##    MERCADO    ##
###################

## Mercado
tela_mercado = tk.Frame(
    janela,
    bg = ("#2b2b2b"),
    borderwidth = 3,
    relief = "solid"
)

##quadro Menu
quadro_mercado = tk.Frame(
    tela_mercado,
    bg="#4b4b4b",
    bd = 3,
    relief="solid"    
)
quadro_mercado.place(
    relwidth= 0.9, relheight= 0.9,
    relx= 0.5, rely= 0.5,
    anchor="center"
)
quadro_mercado.pack_propagate(False)

##quadro espada
quadro_espada = tk.Frame(
    quadro_mercado,
    bg = ("Grey"),
    borderwidth = 3,
    relief = "solid"
)
quadro_espada.place(
    relwidth=0.2, relheight= 0.5,
    relx= 0.2, rely =0.3, 
    anchor = "center",
)
quadro_espada.pack_propagate(False)

##imagem espada
imagem_espadas = {
    "Espada de Ferro": tk.PhotoImage(file = pasta_imagem/"espada de ferro.png"),
    "Espada de Diamante": tk.PhotoImage(file = pasta_imagem/"espada de diamante.png"),
    "Espada de Input": tk.PhotoImage(file = pasta_imagem/"espada de input.png"),
    "Nada_fim": tk.PhotoImage(file=pasta_imagem/"maximo.png")
}

imagem_espada = tk.Label(
    quadro_espada,
    bg="#4b4b4b"
)
imagem_espada.pack(expand=True, fill="both")

def atualizar_imagem_espada():
    imagem_espada.config(
        image=imagem_espadas[espada_atual_loja]
)

##texto espada 1
texto_espada = tk.Label(
    quadro_mercado,
    font = ("Times New Roman", 20, "bold"),
    text = f"{espada_atual_loja}: {espadas[espada_atual_loja]["custo"]}$",
    bg = "#4b4b4b",
    fg = "gold",
)
texto_espada.place(
    relwidth=0.4, relheight=0.1,
    relx= 0.2, rely =0.65, 
    anchor = "center"
)
texto_espada.pack_propagate(False)

## botao de compra espada
comprar_espada = tk.Button(
    quadro_mercado,
    text = "Comprar",
    font = ("Times New Roman", 10, "bold"),
    command = botao_comprar_espada,
    activebackground="#2ebb03",
    activeforeground= "#ffffff",
    bg = "#218b00",
    fg = "White",
    bd = 2,
    relief = "flat",
    cursor="hand2"
)
comprar_espada.place(
    relwidth= 0.2, relheight=0.1,
    relx= 0.2, rely =0.8, 
    anchor = "center"
)
comprar_espada.pack_propagate(False)

##quadro aramdura
quadro_armadura = tk.Frame(
    quadro_mercado,
    bg = ("Grey"),
    borderwidth = 3,
    relief = "solid",
)
quadro_armadura.place(
    relwidth=0.2, relheight=0.5,
    relx= 0.8, rely =0.3, 
    anchor = "center"
)
quadro_armadura.pack_propagate(False)

## imagem armadura
imagem_armaduras = {
    "Armadura de Ferro": tk.PhotoImage(file = pasta_imagem/"armadura de ferro.png"),
    "Armadura de Diamante": tk.PhotoImage(file = pasta_imagem/"armadura de diamante.png"),
    "Armadura de Tupla": tk.PhotoImage(file = pasta_imagem/"armadura de tupla.png"),
    "Nada_fim": tk.PhotoImage(file=pasta_imagem/"maximo.png")
}

imagem_armadura = tk.Label(
    quadro_armadura,
    bg="#4b4b4b"
)
imagem_armadura.pack(expand=True, fill="both")

def atualizar_imagem_armadura():
    imagem_armadura.config(
        image=imagem_armaduras[armadura_atual_loja]
)

## Texto armadura 1
texto_armadura = tk.Label(
    quadro_mercado,
    text = f"{armadura_atual_loja}: {armaduras[armadura_atual_loja]["custo"]}$",
    font = ("Times New Roman", 20, "bold"),
    bg = "#4b4b4b",
    fg = "gold",
)
texto_armadura.place(
    relwidth=0.4, relheight= 0.1,
    relx= 0.8, rely =0.65, 
    anchor = "center",
)
texto_armadura.pack_propagate(False)

## botao de compra aramdura
comprar_armadura = tk.Button(
    quadro_mercado,
    text = "Comprar",
    font = ("Times New Roman", 10, "bold"),
    command = botao_comprar_armadura,
    activebackground="#2ebb03",
    activeforeground= "#ffffff",
    bg = "#218b00",
    fg = "White",
    bd = 2,
    relief = "flat",
    cursor="hand2"
)
comprar_armadura.place(
    relwidth= 0.2, relheight=0.1,
    relx= 0.8, rely =0.8, 
    anchor = "center"
)
comprar_armadura.pack_propagate(False)

## botao sair da loja
sair_mercado = tk.Button(
    quadro_mercado,
    text = "Sair",
    font = ("Times New Roman", 10, "bold"),
    command = botao_sair_mercado,
    activebackground= "#ff2d2d",
    activeforeground='white',
    bg = "#d60000",
    fg = "White",
    bd = 2,
    relief = "solid",
)
sair_mercado.place(
    relwidth= 0.1, relheight=0.1,
    relx= 0.5, rely =0.9, 
    anchor = "center"
)
sair_mercado.pack_propagate(False)

###################
##Seleção no menu##
###################
##    Status     ##
###################

## Tela Status
tela_status = tk.Frame(
    janela,
    bg = ("#2b2b2b"),
    borderwidth = 3,
    relief = "solid"
)

## quadro status meio
quadro_status_meio = tk.Frame(
    tela_status,
    bg="#4b4b4b",
    bd = 3,
    relief="solid"    
)
quadro_status_meio.place(
    relwidth= 0.9, relheight= 0.9,
    relx= 0.5, rely= 0.5,
    anchor="center"
)

## quadro status
quadro_status = tk.Frame(
    tela_status,
    bg = ("Grey"),
    borderwidth = 3,
    relief = "solid",
    width = 200,
    height= 100
    )
quadro_status.place(relx = 0, rely= 0, anchor = "nw")
quadro_status.pack_propagate(False)

label_personagem_status = tk.Label(
    quadro_status_meio,
    bg = "#4b4b4b",
)
label_personagem_status.place(
    relwidth=0.2, relheight=0.5,
    relx=0.5, rely=0.3,
    anchor="center"
)

def animar_personagem_status():
    if not frame_personagem:
        return

    if hasattr(label_personagem_status, "after_id"):
        label_personagem_status.after_cancel(label_personagem_status.after_id)

    animar_gif(label_personagem_status, frame_personagem)

## texto status
texto_status = tk.Label(
    quadro_status,
    text = f"STATUS:\nNome:{nome_do_personagem}\nVida:{jogador["Vida"]}\nDano:{jogador["Dano"]}\nXp:{jogador["xp"]}\nOuro:{jogador["gold"]}",
    font = ("Times New Roman", 10, "bold"),
    bg = "Grey",
    fg = "White",
    justify="left",
    width=20,
    height=6,
    anchor= "nw"
)
texto_status.pack(side = "top", anchor= "nw")
texto_status.pack_propagate(False)

## texto custo de melhorar vida
texto_melhorar_vida = tk.Label(
    quadro_status_meio,
    text = "Custo de melhorar vida: 2xp",
    font = ("Times New Roman", 15,"bold"),
    bg = "#4b4b4b",
    fg = "gold"
)
texto_melhorar_vida.place( 
    relwidth=0.25, relheight=0.08,
    relx= 0.2, rely =0.55, 
    anchor= "center"
)
texto_melhorar_vida.pack_propagate(False)

## texto custo de melhorar dano
texto_melhorar_dano = tk.Label(
    quadro_status_meio,
    text = "Custo de melhorar dano: 2xp",
    font = ("Times New Roman", 15, "bold"),
    bg = "#4b4b4b",
    fg = "gold"
)
texto_melhorar_dano.place(
    relwidth=0.25, relheight=0.08,   
    relx= 0.8, rely =0.55, 
    anchor= "center"
)
texto_melhorar_dano.pack_propagate(False)

##botao sair status
sair_status = tk.Button(
    quadro_status_meio,
    text = "Sair",
    font = ("Times New Roman", 10, "bold"),
    command = botao_sair_status,
    activebackground="#ff2424",
    activeforeground="#ce0000",
    bg = "#be0000",
    fg = "white",
    bd = 2,
    relief = "flat",
    cursor="hand2"
)
sair_status.place(
    relwidth=0.15, relheight=0.08,   
    relx= 0.5, rely =0.9, 
    anchor= "center"
)
sair_status.pack_propagate(False)
 
##botao de upar vida   
melhorar_vida = tk.Button(
    quadro_status_meio,
    text = "Melhorar vida",
    font = ("Times New Roman", 10, "bold"),
    command = botao_melhorar_vida,
    activebackground="#6cfc2a",
    activeforeground= "#ffffff",
    bg = "#36aa00",
    fg = "white",
    bd = 2,
    relief = "flat",
    cursor="hand2"
)
melhorar_vida.place(
    relwidth= 0.2, relheight=0.1,
    relx= 0.2, rely =0.7, 
    anchor = "center"
)
melhorar_vida.pack_propagate(False)

##botao de upar dano   
melhorar_vida = tk.Button(
    quadro_status_meio,
    text = "Melhorar dano",
    font = ("Times New Roman", 10, "bold"),
    command = botao_melhorar_dano,
    activebackground="#ff8d22",
    activeforeground="#ffffff",
    bg = "#d36600",
    fg = "white",
    bd = 2,
    relief = "flat",
    cursor="hand2"
)
melhorar_vida.place(
    relwidth= 0.2, relheight=0.1,
    relx= 0.8, rely =0.7, 
    anchor = "center"
)
melhorar_vida.pack_propagate(False)


###################
##Seleção no menu##
################### LINHA 1000!!!!! meu deus
##  inventario   ##
###################

## Tela inventario 
tela_inventario = tk.Frame(
    janela,
    bg = "#2b2b2b",
    bd=3,
    relief="solid"
)

## quadro inventario 
quadro_inventario = tk.Frame(
    tela_inventario,
    bg="#4b4b4b",
    bd = 3,
    relief="solid"    
)
quadro_inventario.place(
    relwidth= 0.9, relheight= 0.9,
    relx= 0.5, rely= 0.5,
    anchor="center"
)
quadro_inventario.pack_propagate(False)

## inventario imagem
imagem = tk.PhotoImage(file=pasta_imagem/"inventario.png")

imagem_inventario = tk.Label(
    quadro_inventario,
    bg="#4b4b4b",
    image=imagem
)
imagem_inventario.place(
    relx=0.5, rely = 0.5,
    anchor="center"
)

## texto inventario 
texto_itens = tk.Label(
    imagem_inventario,
    text = "Nada",
    font = ("Times New Roman", 20, "bold"),
    bg = "#c26842",
    fg = "white",
)
texto_itens.place(
    relwidth=0.4, relheight=0.4,
    relx=0.5, rely = 0.5,
    anchor="center"
)
texto_itens.pack_propagate(False)

##Saida inventario
sair_inventario = tk.Button(
    quadro_inventario,
    text = "Sair",
    font = ("Times New Roman", 10, "bold"),
    command = botao_sair_inventario,
    activebackground="#ff3131",
    activeforeground="#ffffff",
    bg = "#af0000",
    fg = "white",
    bd = 2,
    relief = "solid",
)
sair_inventario.place(
    relwidth=0.15, relheight=0.08,
    relx= 0.5, rely =0.95, 
    anchor= "s"
)
sair_inventario.pack_propagate(False)

###############
#GANHOUUUU
###############

## Tela ganhar jogo
tela_ganhar_jogo = tk.Frame(
    janela,
    bg = "#2b2b2b",
    bd=3,
    relief="solid"
)

quadro_ganher_jogo = tk.Frame(
    tela_ganhar_jogo,
    bg="#4b4b4b",
    bd = 3,
    relief="solid"    
)
quadro_ganher_jogo.place(
    relwidth= 0.9, relheight= 0.9,
    relx= 0.5, rely= 0.5,
    anchor="center"
)
## texto da vitoria 
texto_vitoria = tk.Label(
    quadro_ganher_jogo,
    text = f"Parabéns! {nome_do_personagem}\n Você zerou Python Adventure",
    font = ("Times New Roman", 30, "bold"),
    bg = "#4b4b4b",
    fg = "gold",
)
texto_vitoria.place(
    relwidth= 0.6, relheight= 0.15,
    relx= 0.5, rely= 0.2,
    anchor="center"
)
texto_vitoria.pack_propagate(False)

## botao sair vitoria
Sair_ganhar_jogo = tk.Button(
    quadro_ganher_jogo,
    text = "SAIR!",
    font = ("Times New Roman", 20, "bold"),
    command = botao_sair_ganhar_jogo,
    activebackground="#ff3f3f",
    activeforeground="white",
    bg = "#af0000",
    fg = "white",
    bd = 2,
    relief = "flat",
)
Sair_ganhar_jogo.place(
    relwidth= 0.3, relheight= 0.15,
    relx= 0.5, rely= 0.7,
    anchor="center"
)
Sair_ganhar_jogo.pack_propagate(False)

janela.mainloop()