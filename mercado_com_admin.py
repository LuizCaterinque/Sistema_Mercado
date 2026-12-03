import json
import os
import hashlib
import secrets
import hmac
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime, date

# O arquivo com os produtos e o estoque fica na mesma pasta deste .py
ARQUIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'produtos.json')
ARQUIVO_ADMIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'admin.json')

# ---------- CATÁLOGO INICIAL ----------
# (nome, preço, estoque)  ou  (nome, preço, estoque, True) para bebida alcoólica
# Nomes em MAIÚSCULO e sem acento (a busca compara assim). Até 17 letras para caber no comprovante.
LISTA_INICIAL = [
    # --- Mercearia ---
    ('ARROZ 5KG', 25.90, 40),
    ('ARROZ 1KG', 6.50, 60),
    ('FEIJAO PRETO 1KG', 8.50, 50),
    ('FEIJAO CARIOCA', 8.90, 50),
    ('MACARRAO 500G', 4.20, 80),
    ('MACARRAO INTEGRAL', 5.90, 30),
    ('MOLHO DE TOMATE', 3.29, 90),
    ('EXTRATO TOMATE', 4.50, 60),
    ('ACUCAR 1KG', 4.99, 70),
    ('ACUCAR MASCAVO', 7.90, 25),
    ('SAL REFINADO 1KG', 2.89, 60),
    ('OLEO SOJA 900ML', 7.99, 70),
    ('AZEITE 500ML', 32.90, 20),
    ('VINAGRE 750ML', 3.99, 40),
    ('FARINHA TRIGO 1KG', 5.49, 50),
    ('FARINHA MANDIOCA', 6.80, 40),
    ('FUBA 500G', 3.20, 30),
    ('AVEIA 200G', 4.90, 30),
    ('CAFE 500G', 17.90, 45),
    ('CAFE SOLUVEL 50G', 9.90, 25),
    ('ACHOCOLATADO 400G', 8.50, 40),
    ('LEITE CONDENSADO', 6.90, 50),
    ('CREME DE LEITE', 3.90, 50),
    ('SARDINHA LATA', 5.90, 40),
    ('ATUM LATA', 7.50, 40),
    ('MILHO VERDE LATA', 3.50, 60),
    ('ERVILHA LATA', 3.50, 60),
    ('GELEIA MORANGO', 7.20, 20),
    ('MAIONESE 500G', 7.90, 35),
    ('KETCHUP 380G', 6.50, 35),
    ('MOSTARDA 200G', 4.50, 30),
    # --- Biscoitos e padaria ---
    ('BISCOITO RECHEADO', 3.49, 100),
    ('BISCOITO AGUA SAL', 3.99, 80),
    ('BISCOITO MARIA', 3.79, 80),
    ('PAO DE FORMA', 8.99, 25),
    ('BOLO PRONTO', 9.90, 15),
    ('TORRADA 140G', 5.50, 30),
    ('CEREAL MATINAL', 12.90, 25),
    # --- Frios e laticínios ---
    ('LEITE 1L', 5.80, 120),
    ('QUEIJO MUSSARELA', 24.90, 20),
    ('QUEIJO PRATO', 26.90, 20),
    ('PRESUNTO 200G', 9.80, 30),
    ('MORTADELA 200G', 7.50, 30),
    ('SALSICHA 500G', 9.90, 40),
    ('MARGARINA 500G', 7.90, 50),
    ('MANTEIGA 200G', 14.90, 30),
    ('IOGURTE 170G', 3.20, 80),
    ('REQUEIJAO 200G', 7.90, 40),
    ('OVOS 12 UN', 13.50, 60),
    ('OVOS 30 UN', 29.90, 25),
    # --- Carnes ---
    ('CARNE MOIDA 500G', 22.50, 25),
    ('FRANGO 1KG', 12.90, 30),
    ('COXA SOBRECOXA', 11.90, 30),
    ('LINGUICA 500G', 14.90, 30),
    ('BIFE BOVINO 500G', 28.90, 20),
    ('PEIXE TILAPIA', 19.90, 15),
    ('HAMBURGUER 672G', 16.90, 25),
    # --- Hortifruti ---
    ('BANANA 1KG', 6.49, 40),
    ('MACA 1KG', 8.99, 30),
    ('LARANJA 1KG', 5.99, 30),
    ('LIMAO 1KG', 6.50, 30),
    ('MAMAO 1KG', 7.90, 20),
    ('MELANCIA 1KG', 3.99, 20),
    ('TOMATE 1KG', 7.99, 40),
    ('BATATA 1KG', 6.99, 50),
    ('CEBOLA 1KG', 5.99, 50),
    ('ALHO 100G', 4.50, 40),
    ('CENOURA 1KG', 5.50, 40),
    ('ALFACE UN', 3.50, 30),
    ('CHUCHU 1KG', 4.90, 25),
    ('ABOBRINHA 1KG', 5.90, 25),
    ('MANDIOCA 1KG', 5.50, 25),
    # --- Bebidas ---
    ('REFRIGERANTE 2L', 9.50, 80),
    ('REFRIGERANTE LATA', 4.50, 100),
    ('SUCO UVA 1L', 8.20, 40),
    ('SUCO LARANJA 1L', 7.90, 40),
    ('AGUA MINERAL 1.5L', 3.00, 100),
    ('AGUA COM GAS', 3.50, 50),
    ('ENERGETICO 250ML', 8.90, 40),
    ('CHA MATE 1L', 5.90, 30),
    ('CERVEJA LATA', 4.50, 150, True),
    ('CERVEJA 600ML', 9.90, 80, True),
    ('CERVEJA LONGNECK', 6.50, 80, True),
    ('VINHO TINTO 750ML', 39.90, 20, True),
    ('VODKA 1L', 29.90, 15, True),
    ('CACHACA 700ML', 14.90, 25, True),
    ('WHISKY 1L', 89.90, 10, True),
    ('ESPUMANTE 750ML', 34.90, 12, True),
    # --- Limpeza ---
    ('SABAO EM PO 1KG', 14.90, 40),
    ('SABAO EM BARRA', 6.90, 50),
    ('DETERGENTE 500ML', 2.59, 90),
    ('AMACIANTE 2L', 13.90, 30),
    ('AGUA SANITARIA 1L', 4.50, 40),
    ('DESINFETANTE 1L', 6.50, 40),
    ('ESPONJA COZINHA', 2.50, 60),
    ('LIMPADOR MULTI', 5.90, 30),
    ('SACO LIXO 30L', 7.90, 40),
    ('PAPEL TOALHA', 4.90, 40),
    ('LA DE ACO', 2.20, 30),
    # --- Higiene ---
    ('PAPEL HIGIENICO', 12.90, 60),
    ('CREME DENTAL 90G', 4.99, 60),
    ('ESCOVA DENTAL', 5.50, 40),
    ('SHAMPOO 350ML', 11.90, 30),
    ('CONDICIONADOR', 11.90, 30),
    ('SABONETE', 1.99, 100),
    ('DESODORANTE', 12.90, 30),
    ('ABSORVENTE', 6.90, 40),
    ('FRALDA M 30UN', 39.90, 20),
    ('ALGODAO 50G', 4.20, 30),
    ('CREME HIDRATANTE', 14.90, 20),
    # --- Outros ---
    ('RACAO CAES 1KG', 14.90, 20),
    ('PILHA AA 4UN', 12.90, 25),
    ('LAMPADA LED', 9.90, 25),
    ('FOSFORO', 2.50, 50),
    ('VELA', 1.50, 40),
    ('CARVAO 3KG', 16.90, 20),
]

# Notas e moedas em CENTAVOS (números inteiros não erram conta, ao contrário do float)
CEDULAS = [(20000, 'nota de R$ 200'), (10000, 'nota de R$ 100'), (5000, 'nota de R$ 50'),
           (2000, 'nota de R$ 20'), (1000, 'nota de R$ 10'), (500, 'nota de R$ 5'),
           (200, 'nota de R$ 2'), (100, 'moeda de R$ 1,00'), (50, 'moeda de R$ 0,50'),
           (25, 'moeda de R$ 0,25'), (10, 'moeda de R$ 0,10'), (5, 'moeda de R$ 0,05'),
           (1, 'moeda de R$ 0,01')]


def catalogo_inicial():
    catalogo = {}
    for codigo, item in enumerate(LISTA_INICIAL, start=1):
        nome, preco, estoque = item[:3]
        catalogo[codigo] = {'nome': nome, 'preco': preco, 'estoque': estoque}
        if len(item) > 3:
            catalogo[codigo]['alcool'] = True
    return catalogo


# ---------- SALVAR E CARREGAR PRODUTOS ----------
def carregar_produtos():
    try:
        with open(ARQUIVO, 'r', encoding='utf-8') as arquivo:
            dados = json.load(arquivo)
        return {int(codigo): p for codigo, p in dados.items()}   # no JSON a chave vira texto
    except (FileNotFoundError, json.JSONDecodeError):
        return catalogo_inicial()


def salvar_produtos():
    with open(ARQUIVO, 'w', encoding='utf-8') as arquivo:
        json.dump(produtos, arquivo, ensure_ascii=False, indent=2)


# ---------- DADOS ----------
produtos = carregar_produtos()
if not os.path.exists(ARQUIVO):
    salvar_produtos()

cupons = {'PROMO10': 10, 'DES5': 5, 'FUNCIONARIO': 10}
carrinho = {}        # {codigo: quantidade}
desconto = 0
cupom_usado = ''
cpf_cliente = ''
comprovantes = 1


# ---------- FUNÇÕES DE CÁLCULO ----------
def calcular_subtotal():
    return sum(produtos[c]['preco'] * q for c, q in carrinho.items())


def calcular_total():
    subtotal = calcular_subtotal()
    return subtotal - subtotal * desconto / 100


def disponivel(codigo):
    """Quantas unidades ainda podem ser colocadas no carrinho."""
    return produtos[codigo]['estoque'] - carrinho.get(codigo, 0)


def linha_valor(rotulo, valor, largura=44):
    """Texto à esquerda e valor encostado na direita (para o comprovante)."""
    v = f'R$ {valor:.2f}'
    return f'{rotulo:<{largura - len(v)}}{v}'


def troco_em_cedulas(valor):
    centavos = round(valor * 100)
    linhas = []
    for valor_cedula, nome in CEDULAS:
        qtd, centavos = divmod(centavos, valor_cedula)
        if qtd:
            linhas.append(f'  {qtd}x {nome}')
    return linhas


# ---------- CPF E IDADE ----------
def validar_cpf(cpf):
    cpf = ''.join(c for c in cpf if c.isdigit())     # tira pontos e traço
    if len(cpf) != 11 or cpf == cpf[0] * 11:         # 111.111.111-11 é inválido
        return False

    for tamanho in (9, 10):                          # confere o 1º e o 2º dígito verificador
        soma = sum(int(cpf[i]) * (tamanho + 1 - i) for i in range(tamanho))
        digito = (soma * 10 % 11) % 10
        if digito != int(cpf[tamanho]):
            return False
    return True


def mascarar_cpf(cpf):
    cpf = ''.join(c for c in cpf if c.isdigit())
    return f'{cpf[:3]}.***.***-{cpf[-2:]}'


def calcular_idade(nascimento):
    hoje = date.today()
    idade = hoje.year - nascimento.year
    if (hoje.month, hoje.day) < (nascimento.month, nascimento.day):
        idade -= 1                                   # ainda não fez aniversário este ano
    return idade


def tem_alcool():
    return any(produtos[c].get('alcool', False) for c in carrinho)


def verificar_idade():
    resultado = {'ok': False, 'cpf': ''}

    win = tk.Toplevel(janela)
    win.title('Verificação de idade')
    win.geometry('340x240')
    win.grab_set()

    tk.Label(win, text='Compra com bebida alcoólica',
             font=('Arial', 12, 'bold')).pack(pady=8)
    tk.Label(win, text='CPF:').pack()
    ent_cpf = tk.Entry(win, width=20)
    ent_cpf.pack()
    tk.Label(win, text='Data de nascimento (dd/mm/aaaa):').pack(pady=(8, 0))
    ent_nasc = tk.Entry(win, width=20)
    ent_nasc.pack()

    def confirmar_idade():
        if not validar_cpf(ent_cpf.get()):
            messagebox.showerror('Erro', 'CPF inválido.', parent=win)
            return
        try:
            nasc = datetime.strptime(ent_nasc.get().strip(), '%d/%m/%Y').date()
        except ValueError:
            messagebox.showerror('Erro', 'Data inválida. Use dd/mm/aaaa.', parent=win)
            return
        if nasc > date.today():
            messagebox.showerror('Erro', 'A data não pode ser no futuro.', parent=win)
            return
        if calcular_idade(nasc) < 18:
            messagebox.showwarning('Venda bloqueada',
                                   'Menor de 18 anos. Remova a bebida alcoólica do carrinho.',
                                   parent=win)
            win.destroy()
            return
        resultado['ok'] = True
        resultado['cpf'] = ''.join(c for c in ent_cpf.get() if c.isdigit())
        win.destroy()

    tk.Button(win, text='Confirmar', command=confirmar_idade).pack(pady=12)
    janela.wait_window(win)          # pausa aqui até a janelinha fechar
    return resultado


# ---------- BUSCA E CARRINHO ----------
def buscar(event=None):
    texto = ent_busca.get().strip().upper()
    lista_busca.delete(*lista_busca.get_children())

    if texto == '':
        resultados = list(produtos)
    elif texto.isdigit():
        resultados = [int(texto)] if int(texto) in produtos else []
    else:
        resultados = [c for c, p in produtos.items() if texto in p['nome']]

    for codigo in resultados:
        p = produtos[codigo]
        disp = disponivel(codigo)
        lista_busca.insert('', 'end', iid=str(codigo),
                           values=(codigo, p['nome'], f"R${p['preco']:.2f}",
                                   disp if disp > 0 else 'ESGOTADO'))

    lbl_aviso.config(text='' if resultados else 'Nenhum produto encontrado.')


def adicionar(event=None):
    sel = lista_busca.selection()
    if not sel:
        filhos = lista_busca.get_children()
        if len(filhos) == 1:          # só sobrou um na busca: adiciona ele
            sel = filhos
        else:
            messagebox.showwarning('Aviso', 'Clique em um produto da lista primeiro.')
            return

    codigo = int(sel[0])
    if disponivel(codigo) <= 0:
        messagebox.showwarning('Estoque', f"{produtos[codigo]['nome']}: sem estoque disponível.")
        return

    carrinho[codigo] = carrinho.get(codigo, 0) + 1
    ent_busca.delete(0, tk.END)       # limpa a busca e mostra tudo de novo
    atualizar_carrinho(codigo)        # (ela também atualiza a lista de produtos)
    ent_busca.focus()


def atualizar_carrinho(selecionar=None):
    tabela.delete(*tabela.get_children())
    for codigo, qtd in carrinho.items():
        p = produtos[codigo]
        tabela.insert('', 'end', iid=str(codigo),
                      values=(codigo, p['nome'], qtd,
                              f"R${p['preco']:.2f}", f"R${p['preco'] * qtd:.2f}"))

    if selecionar in carrinho:
        tabela.selection_set(str(selecionar))

    lbl_total.config(text=f'TOTAL: R${calcular_total():.2f}')
    if desconto > 0:
        lbl_desc.config(text=f'Cupom {cupom_usado}: {desconto}% de desconto')
    else:
        lbl_desc.config(text='')

    buscar()                          # atualiza a coluna de estoque da lista


def item_selecionado():
    sel = tabela.selection()
    if not sel:
        messagebox.showwarning('Aviso', 'Clique em um item do carrinho primeiro.')
        return None
    return int(sel[0])


def aumentar():
    codigo = item_selecionado()
    if codigo is None:
        return
    if disponivel(codigo) <= 0:
        messagebox.showwarning('Estoque', 'Não há mais unidades deste produto em estoque.')
        return
    carrinho[codigo] += 1
    atualizar_carrinho(codigo)


def diminuir():
    codigo = item_selecionado()
    if codigo is None:
        return
    if carrinho[codigo] > 1:
        carrinho[codigo] -= 1
    else:
        messagebox.showinfo('Aviso', 'Quantidade mínima é 1. Use "Remover" para tirar o produto.')
    atualizar_carrinho(codigo)


def remover():
    codigo = item_selecionado()
    if codigo is None:
        return
    del carrinho[codigo]
    atualizar_carrinho()


def aplicar_cupom():
    global desconto, cupom_usado
    nome = ent_cupom.get().strip().upper()
    if nome in cupons:
        desconto = cupons[nome]
        cupom_usado = nome
        messagebox.showinfo('Cupom', f'Cupom aplicado! {desconto}% de desconto.')
    else:
        desconto = 0
        cupom_usado = ''
        messagebox.showwarning('Cupom', 'Cupom inválido, seguindo sem desconto.')
    atualizar_carrinho()


def nova_compra():
    global desconto, cupom_usado, cpf_cliente
    carrinho.clear()
    desconto = 0
    cupom_usado = ''
    cpf_cliente = ''
    ent_cupom.delete(0, tk.END)
    atualizar_carrinho()


# ---------- CADASTRO E ESTOQUE ----------
def novo_produto():
    win = tk.Toplevel(janela)
    win.title('Novo produto')
    win.geometry('320x320')
    win.grab_set()

    tk.Label(win, text='Nome (sem acento):').pack(pady=(10, 0))
    ent_n = tk.Entry(win, width=30)
    ent_n.pack()
    tk.Label(win, text='Preço (R$):').pack(pady=(8, 0))
    ent_p = tk.Entry(win, width=12)
    ent_p.pack()
    tk.Label(win, text='Estoque inicial:').pack(pady=(8, 0))
    ent_e = tk.Entry(win, width=12)
    ent_e.pack()
    var_alcool = tk.BooleanVar()
    tk.Checkbutton(win, text='Bebida alcoólica', variable=var_alcool).pack(pady=8)

    def salvar():
        nome = ent_n.get().strip().upper()
        try:
            preco = float(ent_p.get().replace(',', '.'))
            estoque = int(ent_e.get())
        except ValueError:
            messagebox.showerror('Erro', 'Preço deve ser um número e estoque um número inteiro.',
                                 parent=win)
            return
        if nome == '' or preco <= 0 or estoque < 0:
            messagebox.showerror('Erro', 'Preencha o nome, um preço maior que zero e um estoque válido.',
                                 parent=win)
            return

        codigo = max(produtos) + 1
        produtos[codigo] = {'nome': nome, 'preco': preco, 'estoque': estoque}
        if var_alcool.get():
            produtos[codigo]['alcool'] = True
        salvar_produtos()
        buscar()
        messagebox.showinfo('Cadastrado', f'Produto cadastrado com o código {codigo}.', parent=win)
        win.destroy()

    tk.Button(win, text='Salvar produto', command=salvar).pack(pady=10)


def repor_estoque():
    sel = lista_busca.selection()
    if not sel:
        messagebox.showwarning('Aviso', 'Clique em um produto da lista primeiro.')
        return
    codigo = int(sel[0])
    qtd = simpledialog.askinteger('Repor estoque',
                                  f"Quantas unidades entraram de {produtos[codigo]['nome']}?",
                                  parent=janela, minvalue=1)
    if qtd is None:
        return
    produtos[codigo]['estoque'] += qtd
    salvar_produtos()
    buscar()


def corrigir_estoque():
    sel = lista_busca.selection()
    if not sel:
        messagebox.showwarning('Aviso', 'Clique em um produto da lista primeiro.')
        return

    codigo = int(sel[0])
    p = produtos[codigo]
    novo = simpledialog.askinteger('Corrigir estoque',
                                   f"{p['nome']}\nEstoque atual: {p['estoque']}\n\nQual é o estoque correto?",
                                   parent=janela, minvalue=0)
    if novo is None:                      # clicou em Cancelar
        return

    if novo < carrinho.get(codigo, 0):    # não deixa o estoque ficar menor que o carrinho
        messagebox.showwarning('Aviso',
                               f'Existem {carrinho[codigo]} unidades deste produto no carrinho. '
                               'Remova do carrinho antes de baixar o estoque.')
        return

    p['estoque'] = novo
    salvar_produtos()
    buscar()


# ---------- ACESSO ADMINISTRATIVO ----------
def gerar_hash_senha(senha, salt=None):
    if salt is None:
        salt = secrets.token_hex(16)
    resultado = hashlib.pbkdf2_hmac(
        'sha256', senha.encode('utf-8'), bytes.fromhex(salt), 200000
    ).hex()
    return salt, resultado


def salvar_senha_admin(senha):
    salt, senha_hash = gerar_hash_senha(senha)
    with open(ARQUIVO_ADMIN, 'w', encoding='utf-8') as arquivo:
        json.dump({'salt': salt, 'hash': senha_hash}, arquivo, indent=2)


def senha_admin_configurada():
    return os.path.exists(ARQUIVO_ADMIN)


def conferir_senha_admin(senha):
    try:
        with open(ARQUIVO_ADMIN, 'r', encoding='utf-8') as arquivo:
            dados = json.load(arquivo)
        _, senha_hash = gerar_hash_senha(senha, dados['salt'])
        return hmac.compare_digest(senha_hash, dados['hash'])
    except (OSError, ValueError, KeyError, json.JSONDecodeError):
        messagebox.showerror('Administração', 'Não foi possível ler a configuração da senha.')
        return False


def autenticar_admin():
    if not senha_admin_configurada():
        messagebox.showinfo(
            'Primeiro acesso',
            'Vamos criar a senha da área administrativa. Guarde-a em local seguro.'
        )
        senha = simpledialog.askstring(
            'Criar senha administrativa',
            'Crie uma senha com pelo menos 6 caracteres:',
            show='*',
            parent=janela
        )
        if senha is None:
            return False
        if len(senha) < 6:
            messagebox.showwarning('Senha inválida', 'A senha precisa ter pelo menos 6 caracteres.')
            return False
        confirmacao = simpledialog.askstring(
            'Confirmar senha',
            'Digite a senha novamente:',
            show='*',
            parent=janela
        )
        if confirmacao != senha:
            messagebox.showerror('Senha', 'As senhas não conferem. Tente novamente.')
            return False
        salvar_senha_admin(senha)
        messagebox.showinfo('Administração', 'Senha criada com sucesso!')
        return True

    senha = simpledialog.askstring(
        'Acesso administrativo',
        'Digite a senha do administrador:',
        show='*',
        parent=janela
    )
    if senha is None:
        return False
    if not conferir_senha_admin(senha):
        messagebox.showerror('Acesso negado', 'Senha incorreta.')
        return False
    return True


def alterar_senha_admin():
    atual = simpledialog.askstring(
        'Alterar senha', 'Digite a senha atual:', show='*', parent=janela
    )
    if atual is None:
        return
    if not conferir_senha_admin(atual):
        messagebox.showerror('Acesso negado', 'Senha atual incorreta.')
        return
    nova = simpledialog.askstring(
        'Alterar senha', 'Digite a nova senha (mínimo 6 caracteres):',
        show='*', parent=janela
    )
    if nova is None:
        return
    if len(nova) < 6:
        messagebox.showwarning('Senha inválida', 'A senha precisa ter pelo menos 6 caracteres.')
        return
    confirmar = simpledialog.askstring(
        'Alterar senha', 'Confirme a nova senha:', show='*', parent=janela
    )
    if confirmar != nova:
        messagebox.showerror('Senha', 'As senhas não conferem.')
        return
    salvar_senha_admin(nova)
    messagebox.showinfo('Senha', 'Senha administrativa alterada com sucesso!')


def abrir_acao_admin(janela_admin, funcao):
    janela_admin.destroy()
    funcao()


def abrir_area_admin():
    if not autenticar_admin():
        return

    win = tk.Toplevel(janela)
    win.title('Área administrativa')
    win.geometry('390x310')
    win.resizable(False, False)
    win.transient(janela)
    win.grab_set()

    tk.Label(
        win, text='PAINEL ADMINISTRATIVO',
        font=('Arial', 15, 'bold')
    ).pack(pady=(18, 5))
    tk.Label(
        win, text='Gerencie produtos e estoque',
        font=('Arial', 10), fg='#555555'
    ).pack(pady=(0, 15))

    tk.Button(
        win, text='＋  Cadastrar novo produto', width=30,
        command=lambda: abrir_acao_admin(win, novo_produto)
    ).pack(pady=5)
    tk.Button(
        win, text='＋  Repor estoque', width=30,
        command=lambda: abrir_acao_admin(win, repor_estoque)
    ).pack(pady=5)
    tk.Button(
        win, text='✎  Corrigir estoque', width=30,
        command=lambda: abrir_acao_admin(win, corrigir_estoque)
    ).pack(pady=5)
    tk.Button(
        win, text='🔒  Alterar senha', width=30,
        command=lambda: abrir_acao_admin(win, alterar_senha_admin)
    ).pack(pady=5)
    tk.Button(win, text='Fechar', width=15, command=win.destroy).pack(pady=12)


# ---------- COMPROVANTE ----------
def montar_comprovante(pagamento):
    global comprovantes
    L = 44

    sub = calcular_subtotal()
    agora = datetime.now().strftime('%d/%m/%Y  %H:%M:%S')

    linhas = ['=' * L,
              'MERCADO'.center(L),
              'CUPOM NAO FISCAL'.center(L),
              '=' * L,
              agora.center(L),
              '-' * L,
              f"{'COD':<4}{'PRODUTO':<18}{'QTD':>4}{'UNIT':>8}{'TOTAL':>10}",
              '-' * L]

    itens = 0
    for codigo, qtd in carrinho.items():
        p = produtos[codigo]
        linhas.append(f"{codigo:<4}{p['nome'][:17]:<18}{qtd:>4}"
                      f"{p['preco']:>8.2f}{p['preco'] * qtd:>10.2f}")
        itens += qtd

    linhas.append('-' * L)
    linhas.append(f'QTD. TOTAL DE ITENS: {itens}')
    linhas.append(linha_valor('SUBTOTAL', sub))
    if desconto > 0:
        linhas.append(linha_valor(f'DESCONTO CUPOM {cupom_usado} ({desconto}%)',
                                  -(sub * desconto / 100)))
    linhas.append(linha_valor('TOTAL', calcular_total()))
    linhas.append('-' * L)
    linhas.extend(pagamento)
    if cpf_cliente:
        linhas.append('-' * L)
        linhas.append(f'CPF: {mascarar_cpf(cpf_cliente)}')
    linhas.append('=' * L)
    linhas.append('VOLTE SEMPRE!'.center(L))
    linhas.append('=' * L)
    linhas.append('AV GONSALVES GATO. PARK BELO,290,CENTRO,BELFORD ROXO,RJ')
    linhas.append('DOCUMENTO AUXILIAR DE NOTA FISCAL DO CONSUMIDOR')
    linhas.append('NAO E DOCUMENTO FISCAL'.center(L))
    linhas.append('=' * L)
    linhas.append(f"COMPROVANTE DE Nº{comprovantes}")
    comprovantes += 1
    return '\n'.join(linhas)


def mostrar_comprovante(texto):
    win = tk.Toplevel(janela)
    win.title('Comprovante')
    win.geometry('470x600')

    caixa = tk.Text(win, font=('Courier New', 10), bg='#fffef0', wrap='none')
    caixa.pack(fill='both', expand=True, padx=10, pady=10)
    caixa.insert('1.0', texto)
    caixa.config(state='disabled')          # só leitura

    def salvar():
        nome = 'comprovante_' + datetime.now().strftime('%Y%m%d_%H%M%S') + '.txt'
        with open(nome, 'w', encoding='utf-8') as arquivo:
            arquivo.write(texto)
        messagebox.showinfo('Salvo', f'Comprovante salvo como {nome}', parent=win)

    botoes = tk.Frame(win)
    botoes.pack(pady=(0, 10))
    tk.Button(botoes, text='Salvar em .txt', command=salvar).pack(side='left', padx=5)
    tk.Button(botoes, text='Fechar', command=win.destroy).pack(side='left', padx=5)


# ---------- PAGAMENTO ----------
def finalizar():
    global cpf_cliente

    if not carrinho:
        messagebox.showwarning('Aviso', 'O carrinho está vazio.')
        return

    cpf_cliente = ''
    if tem_alcool():
        verificacao = verificar_idade()
        if not verificacao['ok']:
            return
        cpf_cliente = verificacao['cpf']

    total = calcular_total()

    pag = tk.Toplevel(janela)
    pag.title('Pagamento')
    pag.geometry('400x270')
    pag.grab_set()

    tk.Label(pag, text=f'Total a pagar: R${total:.2f}',
             font=('Arial', 15, 'bold')).pack(pady=10)

    cmb = ttk.Combobox(pag, state='readonly', width=38, values=[
        'À vista dinheiro/cheque',
        'À vista no cartão (5% de desconto)',
        '2X no cartão (sem juros)',
        '3X ou mais no cartão (20% de juros)'])
    cmb.current(0)
    cmb.pack()

    lbl_extra = tk.Label(pag, text='Valor recebido (R$):')
    lbl_extra.pack(pady=(10, 0))
    ent_valor = tk.Entry(pag, width=12)
    ent_valor.pack()

    def trocar_opcao(event=None):
        i = cmb.current()
        if i == 0:
            lbl_extra.config(text='Valor recebido (R$):')
        elif i == 3:
            lbl_extra.config(text='Número de parcelas (3 ou mais):')
        else:
            lbl_extra.config(text='(não precisa preencher)')

    cmb.bind('<<ComboboxSelected>>', trocar_opcao)

    def confirmar():
        i = cmb.current()

        if i == 0:
            try:
                recebido = float(ent_valor.get().replace(',', '.'))
            except ValueError:
                messagebox.showerror('Erro', 'Digite o valor recebido (ex: 50.00).', parent=pag)
                return
            if recebido < total:
                messagebox.showwarning('Valor insuficiente',
                                       f'Ainda faltam R${total - recebido:.2f}', parent=pag)
                return
            troco = recebido - total
            pagamento = ['PAGAMENTO: DINHEIRO/CHEQUE',
                         linha_valor('VALOR RECEBIDO', recebido),
                         linha_valor('TROCO', troco)]
            pagamento.extend(troco_em_cedulas(troco))

        elif i == 1:
            desc_cartao = total * 0.05
            pagamento = ['PAGAMENTO: CARTAO A VISTA',
                         linha_valor('DESCONTO 5%', -desc_cartao),
                         linha_valor('TOTAL PAGO', total - desc_cartao)]

        elif i == 2:
            pagamento = ['PAGAMENTO: CARTAO 2X SEM JUROS',
                         f'2X de R$ {total / 2:.2f}']

        else:
            try:
                parcelas = int(ent_valor.get())
            except ValueError:
                messagebox.showerror('Erro', 'Digite o número de parcelas.', parent=pag)
                return
            if parcelas < 3:
                messagebox.showwarning('Aviso', 'Escolha 3 parcelas ou mais.', parent=pag)
                return
            total_juros = total * 1.20
            pagamento = [f'PAGAMENTO: CARTAO {parcelas}X COM JUROS',
                         linha_valor('JUROS 20%', total_juros - total),
                         linha_valor('TOTAL COM JUROS', total_juros),
                         f'{parcelas}X de R$ {total_juros / parcelas:.2f}']

        texto = montar_comprovante(pagamento)   # monta ANTES de limpar o carrinho

        for codigo, qtd in carrinho.items():    # dá baixa no estoque
            produtos[codigo]['estoque'] -= qtd
        salvar_produtos()

        pag.destroy()
        nova_compra()
        mostrar_comprovante(texto)

    tk.Button(pag, text='Confirmar pagamento', bg='green', fg='white',
              font=('Arial', 11, 'bold'), command=confirmar).pack(pady=15)


# ---------- JANELA PRINCIPAL ----------
janela = tk.Tk()
janela.title('MERCADO')
janela.geometry('1100x720')
janela.columnconfigure(0, weight=3)    # esquerda ocupa mais espaço
janela.columnconfigure(1, weight=2)
janela.rowconfigure(0, weight=1)

estilo = ttk.Style()
estilo.configure('Treeview', rowheight=28, font=('Arial', 11))
estilo.configure('Treeview.Heading', font=('Arial', 11, 'bold'))

# ===== LADO ESQUERDO =====
frame_esq = tk.Frame(janela)
frame_esq.grid(row=0, column=0, sticky='nsew', padx=10, pady=10)

caixa_carrinho = tk.LabelFrame(frame_esq, text=' CARRINHO ', font=('Arial', 12, 'bold'),
                               bd=3, relief='solid')
caixa_carrinho.pack(fill='both', expand=True)

tabela = ttk.Treeview(caixa_carrinho, columns=('cod', 'nome', 'qtd', 'unit', 'total'),
                      show='headings')
for col, titulo, larg in [('cod', 'Cód', 50), ('nome', 'Produto', 240), ('qtd', 'Qtd', 60),
                          ('unit', 'VL Unit', 100), ('total', 'VL Total', 110)]:
    tabela.heading(col, text=titulo)
    tabela.column(col, width=larg)
scroll = ttk.Scrollbar(caixa_carrinho, orient='vertical', command=tabela.yview)
tabela.configure(yscrollcommand=scroll.set)
tabela.pack(side='left', fill='both', expand=True)
scroll.pack(side='right', fill='y')

frame_botoes = tk.Frame(frame_esq)
frame_botoes.pack(pady=8)
tk.Button(frame_botoes, text='  +  ', font=('Arial', 12, 'bold'), command=aumentar).pack(side='left', padx=5)
tk.Button(frame_botoes, text='  −  ', font=('Arial', 12, 'bold'), command=diminuir).pack(side='left', padx=5)
tk.Button(frame_botoes, text='Remover produto', font=('Arial', 11), command=remover).pack(side='left', padx=5)

lbl_total = tk.Label(frame_esq, text='TOTAL: R$0.00', font=('Arial', 30, 'bold'))
lbl_total.pack(pady=(5, 0))
lbl_desc = tk.Label(frame_esq, text='', font=('Arial', 11), fg='green')
lbl_desc.pack()

frame_cupom = tk.Frame(frame_esq)
frame_cupom.pack(pady=10)
tk.Label(frame_cupom, text='Cupom:', font=('Arial', 14)).pack(side='left')
ent_cupom = tk.Entry(frame_cupom, width=14, font=('Arial', 16))
ent_cupom.pack(side='left', padx=8)
tk.Button(frame_cupom, text='APLICAR CUPOM', font=('Arial', 13, 'bold'),
          bg='#1976d2', fg='white', padx=15, pady=5, command=aplicar_cupom).pack(side='left')

# ===== LADO DIREITO =====
frame_dir = tk.Frame(janela)
frame_dir.grid(row=0, column=1, sticky='nsew', padx=(0, 10), pady=10)

# O botão de finalizar é empacotado primeiro, com side='bottom', para ficar embaixo
tk.Button(frame_dir, text='FINALIZAR COMPRA', font=('Arial', 20, 'bold'),
          bg='green', fg='white', height=3, command=finalizar).pack(side='bottom', fill='x')

caixa_prod = tk.LabelFrame(frame_dir, text=' ADICIONAR PRODUTOS ', font=('Arial', 12, 'bold'),
                           bd=3, relief='solid', padx=10, pady=10)
caixa_prod.pack(fill='both', expand=True, pady=(0, 10))

frame_busca = tk.Frame(caixa_prod)
frame_busca.pack(fill='x')
tk.Label(frame_busca, text='Número ou nome:', font=('Arial', 11)).pack(side='left')
ent_busca = tk.Entry(frame_busca, font=('Arial', 13))
ent_busca.pack(side='left', fill='x', expand=True, padx=8)
ent_busca.bind('<KeyRelease>', buscar)       # filtra enquanto digita
ent_busca.bind('<Return>', adicionar)        # Enter adiciona (se sobrar só 1 produto)

lbl_aviso = tk.Label(caixa_prod, text='', fg='red')
lbl_aviso.pack(anchor='w')

# Ações de cadastro e estoque ficam protegidas pela senha administrativa
frame_admin = tk.Frame(caixa_prod)
frame_admin.pack(side='bottom', fill='x', pady=(6, 0))
tk.Button(
    frame_admin, text='🔐 ÁREA ADMINISTRATIVA',
    font=('Arial', 10, 'bold'), bg='#263238', fg='white',
    command=abrir_area_admin
).pack(fill='x')

tk.Button(caixa_prod, text='ADICIONAR AO CARRINHO', font=('Arial', 13, 'bold'),
          bg='#f57c00', fg='white', pady=6, command=adicionar).pack(side='bottom', fill='x')

# Lista de produtos com barra de rolagem
frame_lista = tk.Frame(caixa_prod)
frame_lista.pack(fill='both', expand=True, pady=5)

lista_busca = ttk.Treeview(frame_lista, columns=('cod', 'nome', 'preco', 'estoque'), show='headings')
for col, titulo, larg in [('cod', 'Cód', 45), ('nome', 'Produto', 170),
                          ('preco', 'Preço', 75), ('estoque', 'Estoque', 80)]:
    lista_busca.heading(col, text=titulo)
    lista_busca.column(col, width=larg)

scroll_busca = ttk.Scrollbar(frame_lista, orient='vertical', command=lista_busca.yview)
lista_busca.configure(yscrollcommand=scroll_busca.set)
lista_busca.pack(side='left', fill='both', expand=True)
scroll_busca.pack(side='right', fill='y')
lista_busca.bind('<Double-1>', adicionar)    # duplo clique também adiciona

buscar()                 # já mostra todos os produtos ao abrir
ent_busca.focus()
janela.mainloop()
