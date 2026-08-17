import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

import logica


# ==================================================
# TEMA / APARÊNCIA
# ==================================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# ==================================================
# PALETA DE CORES
# ==================================================

COR_FUNDO = ("#f3f6fb", "#0f1420")
COR_PAINEL = ("#e8edf5", "#171d2d")
COR_CARTAO = ("#ffffff", "#1e2536")
COR_CARTAO_HOVER = ("#e8eef9", "#28304a")
COR_BORDA = ("#cbd5e1", "#2b3450")
COR_TEXTO = ("#172033", "#e6ecff")
COR_TEXTO_SUAVE = ("#526078", "#9aa4c2")
COR_ACENTO = ("#2563eb", "#3a86ff")
COR_ACENTO_HOVER = ("#1d4ed8", "#2f6fdc")
COR_SUCESSO = ("#15803d", "#22c55e")
COR_ALERTA = ("#b45309", "#f59e0b")
COR_PERIGO = ("#dc2626", "#ef4444")
COR_PERIGO_HOVER = ("#b91c1c", "#c53030")

COR_LIVRE = ("#15803d", "#22c55e")
COR_OCUPADO = ("#dc2626", "#ef4444")

CORES_SALAS = {
    "Lab 1": ("#2563eb", "#3a86ff"),
    "Lab 2": ("#15803d", "#22c55e"),
    "Lab 3": ("#b45309", "#f59e0b"),
    "Lab 4": ("#9333ea", "#a855f7"),
}


# ==================================================
# DADOS
# ==================================================

salas = ["Lab 1", "Lab 2", "Lab 3", "Lab 4"]

lista = logica.carregar_reservas()
usuarios = logica.carregar_usuarios()


# ==================================================
# JANELA PRINCIPAL
# ==================================================

janela = ctk.CTk()
janela.geometry("1280x820")
janela.minsize(1100, 720)
janela.title("LabBooking")
janela.configure(fg_color=COR_FUNDO)


# ==================================================
# UTILITÁRIOS
# ==================================================

def normalizar_nome(campo):

    valor = campo.get().lower()

    valor = "".join(
        c for c in valor
        if c.isalpha() or c in " -"
    )[:50]

    if valor != campo.get():

        campo.delete(0, "end")
        campo.insert(0, valor)


def formatar_pesquisa_data(campo):
    valor = campo.get()
    numeros = "".join(c for c in valor if c.isdigit())[:8]

    if len(numeros) > 4:
        resultado = numeros[:2] + "/" + numeros[2:4] + "/" + numeros[4:]
    elif len(numeros) > 2:
        resultado = numeros[:2] + "/" + numeros[2:]
    else:
        resultado = numeros

    if resultado != valor:
        campo.delete(0, "end")
        campo.insert(0, resultado)


def limpar_janela():

    for widget in janela.winfo_children():

        widget.destroy()


# ==================================================
# TELA DE LOGIN
# ==================================================

def login():

    limpar_janela()

    janela.title("LabBooking - Login")

    fundo = ctk.CTkFrame(
        janela,
        fg_color=COR_FUNDO,
        corner_radius=0
    )
    fundo.pack(fill="both", expand=True)

    lateral = ctk.CTkFrame(
        fundo,
        fg_color=COR_PAINEL,
        corner_radius=0,
        width=480
    )
    lateral.pack(side="left", fill="y")
    lateral.pack_propagate(False)

    ctk.CTkLabel(
        lateral,
        text="LabBooking",
        font=("Segoe UI", 42, "bold"),
        text_color=COR_TEXTO
    ).pack(pady=(160, 10), padx=40)

    ctk.CTkLabel(
        lateral,
        text="Reserva inteligente\nde laboratórios",
        font=("Segoe UI", 20),
        text_color=COR_TEXTO_SUAVE,
        justify="left"
    ).pack(padx=40, anchor="w")

    ctk.CTkLabel(
        lateral,
        text=(
            "• Gestão de horários em tempo real\n"
            "• Calendário visual de reservas\n"
            "• Controle por administrador\n"
            "• Simples, rápido e confiável"
        ),
        font=("Segoe UI", 13),
        text_color=COR_TEXTO_SUAVE,
        justify="left"
    ).pack(pady=(30, 0), padx=40, anchor="w")

    direita = ctk.CTkFrame(
        fundo,
        fg_color=COR_FUNDO,
        corner_radius=0
    )
    direita.pack(side="right", fill="both", expand=True)

    caixa_form = ctk.CTkFrame(
        direita,
        fg_color=COR_CARTAO,
        corner_radius=18,
        border_width=1,
        border_color=COR_BORDA
    )
    caixa_form.place(
        relx=0.5,
        rely=0.5,
        anchor="center",
        relwidth=0.7,
        relheight=0.65
    )

    ctk.CTkLabel(
        caixa_form,
        text="Bem-vindo",
        font=("Segoe UI", 26, "bold"),
        text_color=COR_TEXTO
    ).pack(pady=(40, 4))

    ctk.CTkLabel(
        caixa_form,
        text="Entre para gerenciar suas reservas",
        font=("Segoe UI", 13),
        text_color=COR_TEXTO_SUAVE
    ).pack(pady=(0, 30))

    usuario = ctk.CTkEntry(
        caixa_form,
        placeholder_text="Usuário",
        width=320,
        height=42,
        corner_radius=10,
        border_color=COR_BORDA
    )
    usuario.pack(pady=8)

    senha = ctk.CTkEntry(
        caixa_form,
        placeholder_text="Senha",
        show="•",
        width=320,
        height=42,
        corner_radius=10,
        border_color=COR_BORDA
    )
    senha.pack(pady=8)

    def entrar():

        usuario_valor = usuario.get().strip().lower()
        senha_valor = senha.get()

        dados = usuarios.get(usuario_valor)

        if dados and dados.get("senha") == senha_valor:

            abrir_app(
                usuario_valor,
                dados.get("admin", False)
            )

        else:

            messagebox.showerror(
                "Erro",
                "Usuário ou senha inválidos."
            )

    ctk.CTkButton(
        caixa_form,
        text="Entrar",
        command=entrar,
        width=320,
        height=44,
        corner_radius=10,
        fg_color=COR_ACENTO,
        hover_color=COR_ACENTO_HOVER,
        font=("Segoe UI", 14, "bold")
    ).pack(pady=(24, 8))

    ctk.CTkLabel(
        caixa_form,
        text="Usuários para testes: adm / 123 e user / 123",
        font=("Segoe UI", 11),
        text_color=COR_TEXTO_SUAVE
    ).pack()

    senha.bind("<Return>", lambda e: entrar())
    usuario.bind("<Return>", lambda e: senha.focus())


# ==================================================
# APP PRINCIPAL
# ==================================================

def abrir_app(usuario_logado, eh_admin):

    limpar_janela()
    janela.title("LabBooking")

    abas_abertas = []

    # ==================================================
    # LATERAL
    # ==================================================

    frame_controles = ctk.CTkFrame(
        janela,
        width=290,
        fg_color=COR_PAINEL,
        corner_radius=0
    )
    frame_controles.pack(side="left", fill="y")
    frame_controles.pack_propagate(False)

    topo = ctk.CTkFrame(
        frame_controles,
        fg_color="transparent"
    )
    topo.pack(fill="x", padx=20, pady=(20, 10))

    ctk.CTkLabel(
        topo,
        text="LabBooking",
        font=("Segoe UI", 22, "bold"),
        text_color=COR_TEXTO
    ).pack(anchor="w")

    ctk.CTkLabel(
        topo,
        text=f"👤  {usuario_logado}"
             + ("  •  admin" if eh_admin else ""),
        font=("Segoe UI", 12),
        text_color=COR_TEXTO_SUAVE
    ).pack(anchor="w", pady=(2, 0))

    ctk.CTkFrame(
        frame_controles,
        fg_color=COR_BORDA,
        height=1
    ).pack(fill="x", padx=20, pady=10)

    ctk.CTkLabel(
        frame_controles,
        text="NOVA RESERVA",
        font=("Segoe UI", 11, "bold"),
        text_color=COR_TEXTO_SUAVE
    ).pack(anchor="w", padx=20)

    def _entry(parent, ph):

        e = ctk.CTkEntry(
            parent,
            placeholder_text=ph,
            height=38,
            corner_radius=10,
            border_color=COR_BORDA
        )

        e.pack(
            pady=6,
            padx=20,
            fill="x"
        )

        return e

    nome = _entry(
        frame_controles,
        "Nome do docente"
    )

    nome.bind(
        "<KeyRelease>",
        lambda e: normalizar_nome(nome)
    )

    data = _entry(
        frame_controles,
        "Data (DD/MM/AAAA)"
    )

    data.insert(
        0,
        datetime.now().strftime("%d/%m/%Y")
    )

    data.bind(
        "<KeyRelease>",
        lambda e: logica.formatar_data(data)
    )

    hora_inic = _entry(
        frame_controles,
        "Hora de início (HH:MM)"
    )

    hora_inic.bind(
        "<KeyRelease>",
        lambda e: logica.formatar_hora(hora_inic)
    )

    hora_fim = _entry(
        frame_controles,
        "Hora de término (HH:MM)"
    )

    hora_fim.bind(
        "<KeyRelease>",
        lambda e: logica.formatar_hora(hora_fim)
    )

    sala = ctk.CTkComboBox(
        frame_controles,
        values=salas,
        state="readonly",
        height=38,
        corner_radius=10,
        border_color=COR_BORDA,
        button_color=COR_ACENTO,
        button_hover_color=COR_ACENTO_HOVER
    )

    sala.set(
        logica.t("selecione")
    )

    sala.pack(
        pady=6,
        padx=20,
        fill="x"
    )

    # ==================================================
    # ÁREA DIREITA
    # ==================================================

    frame_visualizacao = ctk.CTkFrame(
        janela,
        fg_color=COR_FUNDO,
        corner_radius=0
    )
    frame_visualizacao.pack(
        side="right",
        fill="both",
        expand=True
    )

    frame_superior = ctk.CTkFrame(
        frame_visualizacao,
        fg_color="transparent",
        height=64
    )
    frame_superior.pack(
        fill="x",
        padx=20,
        pady=(16, 8)
    )

    def botao_topo(texto, comando):

        return ctk.CTkButton(
            frame_superior,
            text=texto,
            command=comando,
            height=40,
            corner_radius=10,
            fg_color=COR_CARTAO,
            hover_color=COR_CARTAO_HOVER,
            text_color=COR_TEXTO,
            border_width=1,
            border_color=COR_BORDA,
            font=("Segoe UI", 13)
        )

    # ==================================================
    # ABAS
    # ==================================================

    abas = ctk.CTkTabview(
        frame_visualizacao,
        fg_color=COR_PAINEL,
        segmented_button_fg_color=COR_CARTAO,
        segmented_button_selected_color=COR_ACENTO,
        segmented_button_selected_hover_color=COR_ACENTO_HOVER,
        segmented_button_unselected_color=COR_CARTAO,
        segmented_button_unselected_hover_color=COR_CARTAO_HOVER,
        corner_radius=14
    )

    abas.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=(4, 20)
    )

    abas.add("Início")
    abas_abertas.append("Início")

    def abrir_aba(nome_aba):

        if nome_aba in abas_abertas:

            abas.set(nome_aba)
            return True

        if len(abas_abertas) >= 8:

            messagebox.showwarning(
                "Limite",
                "O limite de 8 abas foi atingido."
            )

            return False

        abas.add(nome_aba)
        abas_abertas.append(nome_aba)
        abas.set(nome_aba)

        return True

    def fechar_aba_atual():

        atual = abas.get()

        if atual == "Início":

            messagebox.showinfo(
                "Aba principal",
                "A aba Início não pode ser fechada."
            )

            return

        if atual not in abas_abertas:
            return

        abas.delete(atual)
        abas_abertas.remove(atual)
        abas.set("Início")

    botao_topo(
        "🏠  Início",
        lambda: abrir_aba_inicio()
    ).pack(
        side="left",
        padx=(0, 8)
    )

    botao_topo(
        "📖  Visualizar reservas",
        lambda: criar_aba_reservas()
    ).pack(
        side="left",
        padx=8
    )

    botao_topo(
        "⚙  Configurações",
        lambda: configuracoes()
    ).pack(
        side="left",
        padx=8
    )

    ctk.CTkButton(
        frame_superior,
        text="✕  Fechar aba",
        command=fechar_aba_atual,
        height=40,
        corner_radius=10,
        fg_color=COR_CARTAO,
        hover_color=COR_CARTAO_HOVER,
        text_color=COR_TEXTO,
        border_width=1,
        border_color=COR_BORDA,
        font=("Segoe UI", 13)
    ).pack(
        side="right"
    )

    # ==================================================
    # DASHBOARD
    # ==================================================

    def renderizar_inicio(frame):

        for w in frame.winfo_children():
            w.destroy()

        container = ctk.CTkScrollableFrame(
            frame,
            fg_color="transparent"
        )

        container.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        ctk.CTkLabel(
            container,
            text="Painel",
            font=("Segoe UI", 30, "bold"),
            text_color=COR_TEXTO
        ).pack(anchor="w")

        ctk.CTkLabel(
            container,
            text=f"Bem-vindo de volta, {usuario_logado}.",
            font=("Segoe UI", 14),
            text_color=COR_TEXTO_SUAVE
        ).pack(
            anchor="w",
            pady=(2, 20)
        )

        hoje_txt = datetime.now().strftime("%d/%m/%Y")

        total_hoje = len(
            logica.reservas_do_dia(
                lista,
                hoje_txt
            )
        )

        cards_stats = ctk.CTkFrame(
            container,
            fg_color="transparent"
        )

        cards_stats.pack(
            fill="x",
            pady=(0, 24)
        )

        def card_stat(
            pai,
            titulo,
            valor,
            cor
        ):

            card = ctk.CTkFrame(
                pai,
                fg_color=COR_CARTAO,
                corner_radius=14,
                border_width=1,
                border_color=COR_BORDA
            )

            card.pack(
                side="left",
                expand=True,
                fill="both",
                padx=6
            )

            ctk.CTkLabel(
                card,
                text=titulo,
                font=("Segoe UI", 12),
                text_color=COR_TEXTO_SUAVE
            ).pack(
                anchor="w",
                padx=18,
                pady=(16, 4)
            )

            ctk.CTkLabel(
                card,
                text=str(valor),
                font=("Segoe UI", 30, "bold"),
                text_color=cor
            ).pack(
                anchor="w",
                padx=18,
                pady=(0, 16)
            )

        card_stat(
            cards_stats,
            "Total de reservas",
            len(lista),
            COR_ACENTO
        )

        card_stat(
            cards_stats,
            "Laboratórios",
            len(salas),
            COR_SUCESSO
        )

        card_stat(
            cards_stats,
            "Reservas hoje",
            total_hoje,
            COR_ALERTA
        )

        ctk.CTkLabel(
            container,
            text="Próximas reservas",
            font=("Segoe UI", 18, "bold"),
            text_color=COR_TEXTO
        ).pack(
            anchor="w",
            pady=(6, 10)
        )

        logica.ordenar_reservas(lista)

        agora = datetime.now()

        proximas = []

        for r in lista:

            try:

                dt = datetime.strptime(
                    r["data"] + " " + r["inicio"],
                    "%d/%m/%Y %H:%M"
                )

                if dt >= agora.replace(
                    hour=0,
                    minute=0,
                    second=0,
                    microsecond=0
                ):

                    proximas.append(r)

            except (
                KeyError,
                ValueError
            ):

                continue

        proximas = proximas[:6]

        if not proximas:

            ctk.CTkLabel(
                container,
                text="Nenhuma reserva próxima.",
                font=("Segoe UI", 13),
                text_color=COR_TEXTO_SUAVE
            ).pack(
                anchor="w",
                padx=4,
                pady=6
            )

        else:

            for r in proximas:

                cor_sala = CORES_SALAS.get(
                    r["sala"],
                    COR_ACENTO
                )

                linha = ctk.CTkFrame(
                    container,
                    fg_color=COR_CARTAO,
                    corner_radius=10,
                    border_width=1,
                    border_color=COR_BORDA
                )

                linha.pack(
                    fill="x",
                    pady=4
                )

                barra = ctk.CTkFrame(
                    linha,
                    fg_color=cor_sala,
                    width=6,
                    corner_radius=3
                )

                barra.pack(
                    side="left",
                    fill="y",
                    padx=(10, 12),
                    pady=10
                )

                ctk.CTkLabel(
                    linha,
                    text=(
                        f"{r['data']}  ·  "
                        f"{r['inicio']} - {r['fim']}"
                    ),
                    font=("Segoe UI", 13, "bold"),
                    text_color=COR_TEXTO
                ).pack(
                    side="left",
                    padx=(0, 20),
                    pady=14
                )

                ctk.CTkLabel(
                    linha,
                    text=r["sala"],
                    font=("Segoe UI", 13),
                    text_color=cor_sala
                ).pack(
                    side="left",
                    padx=(0, 20)
                )

                ctk.CTkLabel(
                    linha,
                    text=r["nome"],
                    font=("Segoe UI", 13),
                    text_color=COR_TEXTO_SUAVE
                ).pack(
                    side="left",
                    padx=(0, 20)
                )

    def abrir_aba_inicio():

        abas.set("Início")

        renderizar_inicio(
            abas.tab("Início")
        )

    # ==================================================
    # CALENDÁRIO DE RESERVAS
    # ==================================================

    def abrir_detalhes_dia(dia):

        top = ctk.CTkToplevel(janela)

        top.title(
            f"Reservas • {dia['texto']}"
        )

        top.geometry(
            "560x560"
        )

        top.configure(
            fg_color=COR_FUNDO
        )

        ctk.CTkLabel(
            top,
            text=logica.formatar_dia_calendario(
                dia["data"]
            ),
            font=("Segoe UI", 18, "bold"),
            text_color=COR_TEXTO
        ).pack(
            pady=(20, 12),
            padx=20,
            anchor="w"
        )

        area = ctk.CTkScrollableFrame(
            top,
            fg_color="transparent"
        )

        area.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

        if not dia["reservas"]:

            ctk.CTkLabel(
                area,
                text="Sem reservas neste dia.",
                font=("Segoe UI", 13),
                text_color=COR_TEXTO_SUAVE
            ).pack(
                pady=20
            )

            return

        for r in dia["reservas"]:

            cor_sala = CORES_SALAS.get(
                r["sala"],
                COR_ACENTO
            )

            item = ctk.CTkFrame(
                area,
                fg_color=COR_CARTAO,
                corner_radius=10,
                border_width=1,
                border_color=COR_BORDA
            )

            item.pack(
                fill="x",
                pady=6
            )

            barra = ctk.CTkFrame(
                item,
                fg_color=cor_sala,
                width=6,
                corner_radius=3
            )

            barra.pack(
                side="left",
                fill="y",
                padx=(10, 12),
                pady=10
            )

            info = ctk.CTkFrame(
                item,
                fg_color="transparent"
            )

            info.pack(
                side="left",
                fill="both",
                expand=True,
                pady=10
            )

            ctk.CTkLabel(
                info,
                text=(
                    f"{r['inicio']} — "
                    f"{r['fim']}"
                ),
                font=("Segoe UI", 14, "bold"),
                text_color=COR_TEXTO
            ).pack(
                anchor="w"
            )

            ctk.CTkLabel(
                info,
                text=(
                    f"{r['sala']}  •  "
                    f"{r['nome']}"
                ),
                font=("Segoe UI", 12),
                text_color=COR_TEXTO_SUAVE
            ).pack(
                anchor="w"
            )

    def hora_ocupada(
        data,
        sala_nome,
        hora
    ):

        inicio = hora * 60
        fim = inicio + 60

        for reserva in lista:

            if reserva.get("data") != data:
                continue

            if reserva.get("sala") != sala_nome:
                continue

            reserva_inicio = logica.minutos_hora(
                reserva.get("inicio", "")
            )

            reserva_fim = logica.minutos_hora(
                reserva.get("fim", "")
            )

            if (
                reserva_inicio is None
                or reserva_fim is None
            ):
                continue

            if (
                reserva_inicio < fim
                and reserva_fim > inicio
            ):
                return True

        return False


    def criar_cartao_dia(
        pai,
        dia,
        coluna,
        linha
    ):

        cartao = ctk.CTkFrame(
            pai,
            fg_color=COR_CARTAO,
            corner_radius=14,
            border_width=1,
            border_color=COR_BORDA
        )

        cartao.grid(
            row=linha,
            column=coluna,
            padx=8,
            pady=8,
            sticky="nsew"
        )

        cabecalho = ctk.CTkFrame(
            cartao,
            fg_color="transparent"
        )

        cabecalho.pack(
            fill="x",
            padx=14,
            pady=(12, 6)
        )

        hoje_txt = datetime.now().strftime(
            "%d/%m/%Y"
        )

        cor_data = (
            COR_ACENTO
            if dia["texto"] == hoje_txt
            else COR_TEXTO
        )

        ctk.CTkLabel(
            cabecalho,
            text=dia["data"].strftime("%d/%m/%Y"),
            font=("Segoe UI", 18, "bold"),
            text_color=cor_data
        ).pack(
            side="left"
        )

        ctk.CTkLabel(
            cabecalho,
            text=logica.nome_dia_semana(
                dia["data"]
            ),
            font=("Segoe UI", 11),
            text_color=COR_TEXTO_SUAVE
        ).pack(
            side="right",
            pady=5
        )

        ctk.CTkFrame(
            cartao,
            fg_color=COR_BORDA,
            height=1
        ).pack(
            fill="x",
            padx=14,
            pady=(0, 6)
        )

        grade_horas = ctk.CTkFrame(
            cartao,
            fg_color="transparent"
        )

        grade_horas.pack(
            fill="x",
            padx=10,
            pady=(0, 6)
        )

        ctk.CTkLabel(
            grade_horas,
            text="Sala",
            width=55,
            font=("Segoe UI", 8, "bold"),
            text_color=COR_TEXTO_SUAVE
        ).grid(
            row=0,
            column=0,
            padx=2,
            pady=2
        )

        for hora in range(8, 22):

            ctk.CTkLabel(
                grade_horas,
                text=f"{hora:02d}",
                width=22,
                font=("Segoe UI", 7, "bold"),
                text_color=COR_TEXTO_SUAVE
            ).grid(
                row=0,
                column=hora - 7,
                padx=1,
                pady=2
            )

        for numero_sala, sala_nome in enumerate(salas, start=1):

            cor_sala = CORES_SALAS.get(
                sala_nome,
                COR_ACENTO
            )

            ctk.CTkLabel(
                grade_horas,
                text=sala_nome,
                width=55,
                font=("Segoe UI", 8, "bold"),
                text_color=cor_sala
            ).grid(
                row=numero_sala,
                column=0,
                padx=2,
                pady=2
            )

            for hora in range(8, 22):

                ocupado = hora_ocupada(
                    dia["texto"],
                    sala_nome,
                    hora
                )

                ctk.CTkLabel(
                    grade_horas,
                    text="×" if ocupado else "",
                    width=22,
                    height=18,
                    corner_radius=4,
                    fg_color=COR_OCUPADO if ocupado else "transparent",
                    border_width=1,
                    border_color=COR_OCUPADO if ocupado else COR_BORDA,
                    text_color="#ffffff",
                    font=("Segoe UI", 7, "bold")
                ).grid(
                    row=numero_sala,
                    column=hora - 7,
                    padx=1,
                    pady=2
                )

        mostrar = dia["reservas"][:4]

        if not mostrar:

            ctk.CTkLabel(
                cartao,
                text="— sem reservas —",
                font=("Segoe UI", 11, "italic"),
                text_color=COR_TEXTO_SUAVE
            ).pack(
                pady=8
            )

        else:

            for r in mostrar:

                cor_sala = CORES_SALAS.get(
                    r["sala"],
                    COR_ACENTO
                )

                item = ctk.CTkFrame(
                    cartao,
                    fg_color=COR_PAINEL,
                    corner_radius=8
                )

                item.pack(
                    fill="x",
                    padx=10,
                    pady=2
                )

                barra = ctk.CTkFrame(
                    item,
                    fg_color=cor_sala,
                    width=4,
                    corner_radius=2
                )

                barra.pack(
                    side="left",
                    fill="y",
                    padx=(6, 8),
                    pady=5
                )

                texto = (
                    f"{r['inicio']}-{r['fim']}  "
                    f"{r['sala']}  •  "
                    f"{r['nome']}"
                )

                ctk.CTkLabel(
                    item,
                    text=texto,
                    font=("Segoe UI", 10),
                    text_color=COR_TEXTO,
                    justify="left",
                    anchor="w"
                ).pack(
                    side="left",
                    fill="x",
                    expand=True,
                    pady=5,
                    padx=(0, 4)
                )

        if len(dia["reservas"]) > 4:

            ctk.CTkButton(
                cartao,
                text=(
                    f"Ver detalhes "
                    f"({len(dia['reservas'])} reservas) →"
                ),
                command=lambda d=dia:
                    abrir_detalhes_dia(d),
                height=28,
                fg_color="transparent",
                hover_color=COR_CARTAO_HOVER,
                text_color=COR_ACENTO,
                font=("Segoe UI", 11, "bold"),
                corner_radius=6,
                border_width=1,
                border_color=COR_BORDA
            ).pack(
                fill="x",
                padx=10,
                pady=(5, 9)
            )

    def renderizar_calendario_reservas(
        frame,
        termo="",
        mostrar_lista=False
    ):

        for w in frame.winfo_children():
            w.destroy()

        # >>> CORREÇÃO: recarrega TODAS as reservas (passado + futuro) do disco
        # para garantir que nada foi cacheado nem filtrado por sessão.
        lista_completa = logica.carregar_reservas()

        # Sincroniza a lista global usada pelas outras abas
        lista.clear()
        lista.extend(lista_completa)
        # <<< FIM DA CORREÇÃO

        cabec = ctk.CTkFrame(
            frame,
            fg_color="transparent"
        )

        cabec.pack(
            fill="x",
            padx=20,
            pady=(20, 6)
        )

        ctk.CTkLabel(
            cabec,
            text="Calendário de reservas",
            font=("Segoe UI", 26, "bold"),
            text_color=COR_TEXTO
        ).pack(
            side="left"
        )

        ctk.CTkLabel(
            cabec,
            text="Todas as reservas (passadas e futuras)",
            font=("Segoe UI", 12),
            text_color=COR_TEXTO_SUAVE
        ).pack(
            side="right",
            pady=10
        )

        pesquisa = ctk.CTkFrame(
            frame,
            fg_color=COR_CARTAO,
            corner_radius=10,
            border_width=1,
            border_color=COR_BORDA
        )

        pesquisa.pack(
            fill="x",
            padx=20,
            pady=(0, 10)
        )

        campo_pesquisa = ctk.CTkEntry(
            pesquisa,
            placeholder_text="Pesquisar por data (DD/MM/AAAA)",
            height=38,
            corner_radius=9,
            border_color=COR_BORDA
        )

        campo_pesquisa.pack(
            side="left",
            fill="x",
            expand=True,
            padx=10,
            pady=10
        )

        campo_pesquisa.insert(
            0,
            termo
        )

        campo_pesquisa.bind(
            "<KeyRelease>",
            lambda e: formatar_pesquisa_data(campo_pesquisa)
        )

        lista_simples = tk.BooleanVar(
            value=mostrar_lista
        )

        def pesquisar():
            formatar_pesquisa_data(campo_pesquisa)
            renderizar_calendario_reservas(
                frame,
                campo_pesquisa.get().strip(),
                lista_simples.get()
            )

        ctk.CTkButton(
            pesquisa,
            text="🔍 Pesquisar",
            command=pesquisar,
            height=38,
            corner_radius=9,
            fg_color=COR_ACENTO,
            hover_color=COR_ACENTO_HOVER
        ).pack(
            side="left",
            padx=(0, 5),
            pady=10
        )

        ctk.CTkButton(
            pesquisa,
            text="Limpar",
            command=lambda:
                renderizar_calendario_reservas(
                    frame
                ),
            height=38,
            corner_radius=9,
            fg_color=COR_PAINEL,
            hover_color=COR_CARTAO_HOVER,
            text_color=COR_TEXTO
        ).pack(
            side="left",
            padx=(0, 5),
            pady=10
        )

        ctk.CTkCheckBox(
            pesquisa,
            text="LISTA",
            variable=lista_simples,
            command=lambda:
                renderizar_calendario_reservas(
                    frame,
                    campo_pesquisa.get().strip(),
                    lista_simples.get()
                ),
            fg_color=COR_ACENTO,
            hover_color=COR_ACENTO_HOVER,
            text_color=COR_TEXTO
        ).pack(
            side="left",
            padx=(5, 10),
            pady=10
        )

        campo_pesquisa.bind(
            "<Return>",
            lambda e: pesquisar()
        )

        # >>> CORREÇÃO: percorre TODAS as reservas sem qualquer filtro de data
        # (nem "somente futuras", nem "próximos X dias"). Passado e futuro são
        # incluídos igualmente.
        reservas_validas = []

        for r in lista_completa:
            try:
                data_reserva = datetime.strptime(
                    r["data"],
                    "%d/%m/%Y"
                )
                reservas_validas.append(
                    (data_reserva, r)
                )
            except (KeyError, ValueError):
                # Ignora apenas registros com data inválida/ausente
                continue

        # Ordena cronologicamente: mais antigas primeiro, mais recentes por último
        reservas_validas.sort(
            key=lambda item: item[0]
        )
        # <<< FIM DA CORREÇÃO

        if not reservas_validas:
            ctk.CTkLabel(
                frame,
                text="Nenhuma reserva encontrada.",
                font=("Segoe UI", 14),
                text_color=COR_TEXTO_SUAVE
            ).pack(
                pady=40
            )

            return

        datas = sorted({
            data_reserva
            for data_reserva, _ in reservas_validas
        })

        dias = []

        for data_reserva in datas:
            reservas_dia = [
                r for data_item, r in reservas_validas
                if data_item == data_reserva
            ]

            # Filtro de PESQUISA (não filtro de período): só aplica se o
            # usuário digitou algo no campo de pesquisa.
            if termo and termo not in data_reserva.strftime("%d/%m/%Y"):
                continue

            dias.append({
                "data": data_reserva,
                "texto": data_reserva.strftime("%d/%m/%Y"),
                "reservas": reservas_dia
            })

        grade = ctk.CTkScrollableFrame(
            frame,
            fg_color="transparent"
        )

        grade.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=(0, 20)
        )

        if not dias:
            ctk.CTkLabel(
                grade,
                text=(
                    "Nenhuma reserva encontrada "
                    "para essa pesquisa."
                ),
                font=("Segoe UI", 14),
                text_color=COR_TEXTO_SUAVE
            ).pack(
                pady=40
            )

            return

        if mostrar_lista:
            for dia in dias:
                for r in dia["reservas"]:
                    ctk.CTkLabel(
                        grade,
                        text=(
                            f"{r.get('data', dia['texto'])}  ·  "
                            f"{r.get('inicio', '')}-{r.get('fim', '')}  ·  "
                            f"{r.get('sala', '')}  ·  "
                            f"{r.get('nome', '')}"
                        ),
                        font=("Segoe UI", 12),
                        text_color=COR_TEXTO,
                        fg_color="transparent",
                        anchor="w"
                    ).pack(
                        fill="x",
                        padx=12,
                        pady=4
                    )

            return

        colunas = 3

        for c in range(colunas):
            grade.grid_columnconfigure(
                c,
                weight=1,
                uniform="col"
            )

        for i, dia in enumerate(dias):
            linha = i // colunas
            coluna = i % colunas

            criar_cartao_dia(
                grade,
                dia,
                coluna,
                linha
            )

    def criar_aba_reservas():

        nome_aba = "Reservas"

        if nome_aba in abas_abertas:

            abas.set(nome_aba)

            frame = abas.tab(
                nome_aba
            )

        else:

            if not abrir_aba(nome_aba):
                return

            frame = abas.tab(
                nome_aba
            )

        renderizar_calendario_reservas(
            frame
        )

    # ==================================================
    # ATUALIZAÇÃO DAS ABAS
    # ==================================================

    def atualizar_visoes():

        if "Início" in abas_abertas:

            renderizar_inicio(
                abas.tab("Início")
            )

        if "Reservas" in abas_abertas:

            renderizar_calendario_reservas(
                abas.tab("Reservas")
            )

    # ==================================================
    # ENVIO DE RESERVA
    # ==================================================

    def enviar():

        data_reserva = data.get().strip()
        hora_reserva = hora_inic.get().strip()

        try:
            inicio = datetime.strptime(
                f"{data_reserva} {hora_reserva}",
                "%d/%m/%Y %H:%M"
            )

            if inicio < datetime.now():
                messagebox.showerror(
                    "Erro",
                    "Não é possível reservar um horário no passado."
                )
                return

        except ValueError:
            pass

        resultado = logica.enviar_reserva(
            nome,
            data,
            hora_inic,
            hora_fim,
            sala,
            lista,
            salas
        )

        if resultado:

            atualizar_visoes()

    ctk.CTkButton(
        frame_controles,
        text="✓  Enviar reserva",
        command=enviar,
        height=42,
        corner_radius=10,
        fg_color=COR_ACENTO,
        hover_color=COR_ACENTO_HOVER,
        font=("Segoe UI", 13, "bold")
    ).pack(
        pady=(12, 6),
        padx=20,
        fill="x"
    )

    ctk.CTkFrame(
        frame_controles,
        fg_color=COR_BORDA,
        height=1
    ).pack(
        fill="x",
        padx=20,
        pady=14
    )

    ctk.CTkLabel(
        frame_controles,
        text="AÇÕES",
        font=("Segoe UI", 11, "bold"),
        text_color=COR_TEXTO_SUAVE
    ).pack(
        anchor="w",
        padx=20
    )

    # ==================================================
    # EDITAR
    # ==================================================

    def abrir_edicao():

        nome_aba = "Editar"

        if nome_aba in abas_abertas:

            abas.set(nome_aba)
            return

        if not abrir_aba(nome_aba):
            return

        criar_edicao(
            abas.tab(nome_aba)
        )

    def criar_edicao(frame):

        wrapper = ctk.CTkFrame(
            frame,
            fg_color="transparent"
        )

        wrapper.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=25
        )

        ctk.CTkLabel(
            wrapper,
            text="Editar reserva",
            font=("Segoe UI", 24, "bold"),
            text_color=COR_TEXTO
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            wrapper,
            text=(
                "Busque as reservas de um professor "
                "e altere."
            ),
            font=("Segoe UI", 12),
            text_color=COR_TEXTO_SUAVE
        ).pack(
            anchor="w",
            pady=(2, 16)
        )

        card = ctk.CTkFrame(
            wrapper,
            fg_color=COR_CARTAO,
            corner_radius=14,
            border_width=1,
            border_color=COR_BORDA
        )

        card.pack(
            fill="x"
        )

        nome_edt = ctk.CTkEntry(
            card,
            placeholder_text="Nome do professor",
            height=40,
            corner_radius=10,
            border_color=COR_BORDA
        )

        nome_edt.bind(
            "<KeyRelease>",
            lambda e: normalizar_nome(nome_edt)
        )

        nome_edt.pack(
            pady=(16, 8),
            padx=16,
            fill="x"
        )

        selecao = ctk.CTkComboBox(
            card,
            values=[""],
            state="readonly",
            height=40,
            corner_radius=10,
            border_color=COR_BORDA,
            button_color=COR_ACENTO,
            button_hover_color=COR_ACENTO_HOVER
        )

        selecao.set(
            "Selecione a reserva"
        )

        selecao.pack(
            pady=8,
            padx=16,
            fill="x"
        )

        def buscar():

            nome_busca = (
                nome_edt.get()
                .strip()
                .lower()
            )

            reservas = [
                r for r in lista
                if r.get(
                    "nome",
                    ""
                ).strip().lower()
                == nome_busca
            ]

            valores = [
                (
                    f"{r['data']} | "
                    f"{r['inicio']}-{r['fim']} | "
                    f"{r['sala']}"
                )
                for r in reservas
            ]

            if valores:

                selecao.configure(
                    values=valores
                )

                selecao.set(
                    valores[0]
                )

            else:

                selecao.configure(
                    values=[""]
                )

                selecao.set(
                    "Nenhuma reserva encontrada"
                )

        botoes = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        botoes.pack(
            fill="x",
            padx=16,
            pady=(4, 16)
        )

        ctk.CTkButton(
            botoes,
            text="🔍  Buscar reservas",
            command=buscar,
            height=40,
            corner_radius=10,
            fg_color=COR_PAINEL,
            hover_color=COR_CARTAO_HOVER,
            text_color=COR_TEXTO,
            border_width=1,
            border_color=COR_BORDA
        ).pack(
            side="left",
            expand=True,
            fill="x",
            padx=(0, 6)
        )

        def editar():

            valor = selecao.get()

            if (
                not valor
                or valor == "Nenhuma reserva encontrada"
            ):

                messagebox.showwarning(
                    "Editar",
                    "Selecione uma reserva."
                )

                return

            for reserva in lista:

                identificacao = (
                    f"{reserva['data']} | "
                    f"{reserva['inicio']}-"
                    f"{reserva['fim']} | "
                    f"{reserva['sala']}"
                )

                if identificacao != valor:
                    continue

                janela_ed = ctk.CTkToplevel(
                    janela
                )

                janela_ed.title(
                    "Editar reserva"
                )

                janela_ed.geometry(
                    "420x460"
                )

                janela_ed.configure(
                    fg_color=COR_FUNDO
                )

                ctk.CTkLabel(
                    janela_ed,
                    text="Editar reserva",
                    font=("Segoe UI", 18, "bold"),
                    text_color=COR_TEXTO
                ).pack(
                    pady=(20, 14)
                )

                campos = []

                dados = [
                    ("Nome", reserva["nome"]),
                    ("Data", reserva["data"]),
                    ("Início", reserva["inicio"]),
                    ("Fim", reserva["fim"]),
                ]

                for texto, atual in dados:

                    campo = ctk.CTkEntry(
                        janela_ed,
                        placeholder_text=texto,
                        height=40,
                        corner_radius=10,
                        border_color=COR_BORDA
                    )

                    campo.insert(
                        0,
                        atual
                    )

                    campo.pack(
                        pady=6,
                        padx=25,
                        fill="x"
                    )

                    campos.append(campo)

                campos[0].bind(
                    "<KeyRelease>",
                    lambda e:
                        normalizar_nome(
                            campos[0]
                        )
                )

                campos[1].bind(
                    "<KeyRelease>",
                    lambda e:
                        logica.formatar_data(
                            campos[1]
                        )
                )

                campos[2].bind(
                    "<KeyRelease>",
                    lambda e:
                        logica.formatar_hora(
                            campos[2]
                        )
                )

                campos[3].bind(
                    "<KeyRelease>",
                    lambda e:
                        logica.formatar_hora(
                            campos[3]
                        )
                )

                sala_ed = ctk.CTkComboBox(
                    janela_ed,
                    values=salas,
                    state="readonly",
                    height=40,
                    corner_radius=10,
                    border_color=COR_BORDA,
                    button_color=COR_ACENTO,
                    button_hover_color=COR_ACENTO_HOVER
                )

                sala_ed.set(
                    reserva["sala"]
                )

                sala_ed.pack(
                    pady=6,
                    padx=25,
                    fill="x"
                )

                def salvar():

                    valores = [
                        c.get().strip()
                        for c in campos
                    ]

                    try:
                        inicio_editado = datetime.strptime(
                            f"{valores[1]} {valores[2]}",
                            "%d/%m/%Y %H:%M"
                        )

                        if inicio_editado < datetime.now():
                            messagebox.showerror(
                                "Erro",
                                "Não é possível reservar um horário no passado."
                            )
                            return
                    except ValueError:
                        pass

                    ok, erro = (
                        logica.validar_reserva(
                            valores[0],
                            valores[1],
                            valores[2],
                            valores[3],
                            sala_ed.get(),
                            lista,
                            salas,
                            reserva
                        )
                    )

                    if not ok:

                        messagebox.showerror(
                            logica.t("erro"),
                            erro
                        )

                        return

                    reserva.update({
                        "nome": valores[0],
                        "data": valores[1],
                        "inicio": valores[2],
                        "fim": valores[3],
                        "sala": sala_ed.get()
                    })

                    logica.ordenar_reservas(
                        lista
                    )

                    logica.salvar_reservas(
                        lista
                    )

                    janela_ed.destroy()

                    messagebox.showinfo(
                        logica.t("sucesso"),
                        logica.t("editada")
                    )

                    atualizar_visoes()

                ctk.CTkButton(
                    janela_ed,
                    text="Salvar edição",
                    command=salvar,
                    height=42,
                    corner_radius=10,
                    fg_color=COR_ACENTO,
                    hover_color=COR_ACENTO_HOVER,
                    font=("Segoe UI", 13, "bold")
                ).pack(
                    pady=18,
                    padx=25,
                    fill="x"
                )

                break

        ctk.CTkButton(
            botoes,
            text="✏  Carregar e editar",
            command=editar,
            height=40,
            corner_radius=10,
            fg_color=COR_ACENTO,
            hover_color=COR_ACENTO_HOVER,
            font=("Segoe UI", 13, "bold")
        ).pack(
            side="left",
            expand=True,
            fill="x",
            padx=(6, 0)
        )

    # ==================================================
    # EXCLUSÃO
    # ==================================================

    def abrir_exclusao():

        nome_aba = "Excluir"

        if nome_aba in abas_abertas:

            abas.set(nome_aba)
            return

        if not abrir_aba(nome_aba):
            return

        criar_exclusao(
            abas.tab(nome_aba)
        )

    def criar_exclusao(frame):

        wrapper = ctk.CTkFrame(
            frame,
            fg_color="transparent"
        )

        wrapper.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=25
        )

        ctk.CTkLabel(
            wrapper,
            text="Excluir reserva",
            font=("Segoe UI", 24, "bold"),
            text_color=COR_TEXTO
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            wrapper,
            text=(
                "Pesquise um professor, marque as reservas "
                "e exclua as selecionadas."
            ),
            font=("Segoe UI", 12),
            text_color=COR_TEXTO_SUAVE
        ).pack(
            anchor="w",
            pady=(2, 16)
        )

        card = ctk.CTkFrame(
            wrapper,
            fg_color=COR_CARTAO,
            corner_radius=14,
            border_width=1,
            border_color=COR_BORDA
        )

        card.pack(
            fill="both",
            expand=True
        )

        nome_del = ctk.CTkEntry(
            card,
            placeholder_text="Nome do professor",
            height=40,
            corner_radius=10,
            border_color=COR_BORDA
        )

        nome_del.bind(
            "<KeyRelease>",
            lambda e: normalizar_nome(
                nome_del
            )
        )

        nome_del.pack(
            pady=(16, 8),
            padx=16,
            fill="x"
        )

        linha_horas = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        linha_horas.pack(
            fill="x",
            padx=16
        )

        hora_inic_del = ctk.CTkEntry(
            linha_horas,
            placeholder_text="Hora de início",
            height=40,
            corner_radius=10,
            border_color=COR_BORDA
        )

        hora_inic_del.pack(
            side="left",
            expand=True,
            fill="x",
            padx=(0, 6),
            pady=8
        )

        hora_fim_del = ctk.CTkEntry(
            linha_horas,
            placeholder_text="Hora de término",
            height=40,
            corner_radius=10,
            border_color=COR_BORDA
        )

        hora_fim_del.pack(
            side="left",
            expand=True,
            fill="x",
            padx=(6, 0),
            pady=8
        )

        hora_inic_del.bind(
            "<KeyRelease>",
            logica.formatar_hora_delete
        )

        hora_fim_del.bind(
            "<KeyRelease>",
            logica.formatar_hora_delete
        )

        ctk.CTkLabel(
            card,
            text=(
                "Os horários continuam disponíveis como "
                "filtro alternativo. Para excluir, você "
                "também pode simplesmente marcar as caixas."
            ),
            font=("Segoe UI", 10),
            text_color=COR_TEXTO_SUAVE,
            justify="left"
        ).pack(
            anchor="w",
            padx=16,
            pady=(0, 8)
        )

        area_reservas = ctk.CTkScrollableFrame(
            card,
            fg_color=COR_PAINEL,
            corner_radius=10,
            border_width=1,
            border_color=COR_BORDA
        )

        area_reservas.pack(
            padx=16,
            pady=8,
            fill="both",
            expand=True
        )

        selecoes = []

        def limpar_resultados():

            for widget in area_reservas.winfo_children():
                widget.destroy()

            selecoes.clear()

        def mostrar_resultados():

            limpar_resultados()

            nome_valor = (
                nome_del.get()
                .strip()
                .lower()
            )

            if not nome_valor:

                messagebox.showwarning(
                    "Pesquisa",
                    "Informe o nome do professor."
                )

                return

            reservas = [
                r for r in lista
                if r.get(
                    "nome",
                    ""
                ).strip().lower()
                == nome_valor
            ]

            logica.ordenar_reservas(
                reservas
            )

            if not reservas:

                ctk.CTkLabel(
                    area_reservas,
                    text="Nenhuma reserva encontrada.",
                    font=("Segoe UI", 12),
                    text_color=COR_TEXTO_SUAVE
                ).pack(
                    pady=25
                )

                return

            ctk.CTkLabel(
                area_reservas,
                text=(
                    f"{len(reservas)} reserva(s) encontrada(s). "
                    "Marque as que deseja excluir:"
                ),
                font=("Segoe UI", 11, "bold"),
                text_color=COR_TEXTO
            ).pack(
                anchor="w",
                padx=8,
                pady=(8, 10)
            )

            for reserva in reservas:

                variavel = tk.BooleanVar(
                    value=False
                )

                selecoes.append(
                    (reserva, variavel)
                )

                item = ctk.CTkFrame(
                    area_reservas,
                    fg_color=COR_CARTAO,
                    corner_radius=8,
                    border_width=1,
                    border_color=COR_BORDA
                )

                item.pack(
                    fill="x",
                    pady=3,
                    padx=4
                )

                texto = (
                    f"{reserva['data']}   •   "
                    f"{reserva['inicio']} - "
                    f"{reserva['fim']}   •   "
                    f"{reserva['sala']}"
                )

                ctk.CTkCheckBox(
                    item,
                    text=texto,
                    variable=variavel,
                    fg_color=COR_ACENTO,
                    hover_color=COR_ACENTO_HOVER,
                    text_color=COR_TEXTO,
                    font=("Segoe UI", 11)
                ).pack(
                    anchor="w",
                    padx=10,
                    pady=10
                )

        def excluir_selecionadas():

            selecionadas = [
                reserva
                for reserva, variavel
                in selecoes
                if variavel.get()
            ]

            if selecionadas:

                for reserva in selecionadas:

                    if reserva in lista:
                        lista.remove(reserva)

                logica.salvar_reservas(
                    lista
                )

                messagebox.showinfo(
                    logica.t("sucesso"),
                    (
                        f"{len(selecionadas)} "
                        "reserva(s) excluída(s) com sucesso."
                    )
                )

                mostrar_resultados()
                atualizar_visoes()

                return

            nome_valor = (
                nome_del.get()
                .strip()
                .lower()
            )

            inicio = (
                hora_inic_del.get()
                .strip()
            )

            fim = (
                hora_fim_del.get()
                .strip()
            )

            if not inicio or not fim:

                messagebox.showwarning(
                    "Excluir reserva",
                    (
                        "Marque uma ou mais reservas "
                        "ou informe os horários de início "
                        "e término."
                    )
                )

                return

            for reserva in lista:

                if (
                    reserva.get(
                        "nome",
                        ""
                    ).strip().lower()
                    == nome_valor
                    and reserva.get(
                        "inicio"
                    ) == inicio
                    and reserva.get(
                        "fim"
                    ) == fim
                ):

                    lista.remove(
                        reserva
                    )

                    logica.salvar_reservas(
                        lista
                    )

                    messagebox.showinfo(
                        logica.t("sucesso"),
                        logica.t("excluida")
                    )

                    mostrar_resultados()
                    atualizar_visoes()

                    return

            messagebox.showerror(
                logica.t("erro"),
                logica.t("nao_encontrada")
            )

        botoes = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        botoes.pack(
            fill="x",
            padx=16,
            pady=(4, 16)
        )

        ctk.CTkButton(
            botoes,
            text="🔍  Pesquisar reservas",
            command=mostrar_resultados,
            height=40,
            corner_radius=10,
            fg_color=COR_PAINEL,
            hover_color=COR_CARTAO_HOVER,
            text_color=COR_TEXTO,
            border_width=1,
            border_color=COR_BORDA
        ).pack(
            side="left",
            expand=True,
            fill="x",
            padx=(0, 6)
        )

        ctk.CTkButton(
            botoes,
            text="🗑  Excluir selecionadas",
            command=excluir_selecionadas,
            height=40,
            corner_radius=10,
            fg_color=COR_PERIGO,
            hover_color=COR_PERIGO_HOVER,
            font=("Segoe UI", 13, "bold")
        ).pack(
            side="left",
            expand=True,
            fill="x",
            padx=(6, 0)
        )

    # ==================================================
    # CONFIGURAÇÕES
    # ==================================================

    def configuracoes():

        nome_aba = "Configurações"

        if nome_aba in abas_abertas:

            abas.set(nome_aba)
            return

        if not abrir_aba(nome_aba):
            return

        frame = abas.tab(
            nome_aba
        )

        wrapper = ctk.CTkFrame(
            frame,
            fg_color="transparent"
        )

        wrapper.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=25
        )

        ctk.CTkLabel(
            wrapper,
            text="Configurações",
            font=("Segoe UI", 24, "bold"),
            text_color=COR_TEXTO
        ).pack(
            anchor="w",
            pady=(0, 20)
        )

        card_tema = ctk.CTkFrame(
            wrapper,
            fg_color=COR_CARTAO,
            corner_radius=14,
            border_width=1,
            border_color=COR_BORDA
        )

        card_tema.pack(
            fill="x",
            pady=(0, 16)
        )

        ctk.CTkLabel(
            card_tema,
            text="Aparência",
            font=("Segoe UI", 16, "bold"),
            text_color=COR_TEXTO
        ).pack(
            anchor="w",
            padx=18,
            pady=(16, 4)
        )

        ctk.CTkLabel(
            card_tema,
            text=(
                "Escolha entre tema escuro, claro "
                "ou o tema do sistema."
            ),
            font=("Segoe UI", 12),
            text_color=COR_TEXTO_SUAVE
        ).pack(
            anchor="w",
            padx=18
        )

        tema = ctk.CTkComboBox(
            card_tema,
            values=[
                "dark",
                "light",
                "system"
            ],
            state="readonly",
            height=40,
            corner_radius=10,
            border_color=COR_BORDA,
            button_color=COR_ACENTO,
            button_hover_color=COR_ACENTO_HOVER
        )

        tema.set(
            ctk.get_appearance_mode().lower()
        )

        tema.pack(
            pady=12,
            padx=18,
            fill="x"
        )

        def aplicar_tema():

            novo_tema = tema.get()

            ctk.set_appearance_mode(
                novo_tema
            )

            janela.configure(
                fg_color=COR_FUNDO
            )

            if "Início" in abas_abertas:

                renderizar_inicio(
                    abas.tab("Início")
                )

            if "Reservas" in abas_abertas:

                renderizar_calendario_reservas(
                    abas.tab("Reservas")
                )

            messagebox.showinfo(
                "Aparência",
                "Tema aplicado com sucesso."
            )     

        ctk.CTkButton(
            card_tema,
            text="Aplicar tema",
            command=aplicar_tema,
            height=40,
            corner_radius=10,
            fg_color=COR_ACENTO,
            hover_color=COR_ACENTO_HOVER,
            font=("Segoe UI", 13, "bold")
        ).pack(
            pady=(0, 16),
            padx=18,
            fill="x"
        )

        if eh_admin:

            card_user = ctk.CTkFrame(
                wrapper,
                fg_color=COR_CARTAO,
                corner_radius=14,
                border_width=1,
                border_color=COR_BORDA
            )

            card_user.pack(
                fill="x"
            )

            ctk.CTkLabel(
                card_user,
                text="Criar usuário",
                font=("Segoe UI", 16, "bold"),
                text_color=COR_TEXTO
            ).pack(
                anchor="w",
                padx=18,
                pady=(16, 4)
            )

            ctk.CTkLabel(
                card_user,
                text=(
                    "Apenas administradores podem "
                    "criar usuários."
                ),
                font=("Segoe UI", 12),
                text_color=COR_TEXTO_SUAVE
            ).pack(
                anchor="w",
                padx=18
            )

            novo = ctk.CTkEntry(
                card_user,
                placeholder_text="Nome de usuário",
                height=40,
                corner_radius=10,
                border_color=COR_BORDA
            )

            novo.pack(
                pady=(12, 6),
                padx=18,
                fill="x"
            )

            nova_senha = ctk.CTkEntry(
                card_user,
                placeholder_text="Senha",
                show="•",
                height=40,
                corner_radius=10,
                border_color=COR_BORDA
            )

            nova_senha.pack(
                pady=6,
                padx=18,
                fill="x"
            )

            def criar():

                usuario_novo = (
                    novo.get()
                    .strip()
                    .lower()
                )

                senha_nova = (
                    nova_senha.get()
                )

                if (
                    not usuario_novo
                    or not senha_nova
                ):

                    messagebox.showerror(
                        "Erro",
                        "Preencha usuário e senha."
                    )

                    return

                if usuario_novo in usuarios:

                    messagebox.showerror(
                        "Erro",
                        "Usuário já existe."
                    )

                    return

                usuarios[usuario_novo] = {
                    "senha": senha_nova,
                    "admin": False
                }

                logica.salvar_arquivo(
                    logica.ARQUIVO_USUARIOS,
                    usuarios
                )

                novo.delete(
                    0,
                    "end"
                )

                nova_senha.delete(
                    0,
                    "end"
                )

                messagebox.showinfo(
                    "Sucesso",
                    "Usuário criado."
                )

            ctk.CTkButton(
                card_user,
                text="Criar usuário",
                command=criar,
                height=40,
                corner_radius=10,
                fg_color=COR_ACENTO,
                hover_color=COR_ACENTO_HOVER,
                font=("Segoe UI", 13, "bold")
            ).pack(
                pady=(12, 16),
                padx=18,
                fill="x"
            )

   # ==================================================
# BOTÕES ADMINISTRATIVOS
# ==================================================

    if eh_admin:

        ctk.CTkButton(
        frame_controles,
        text="✏  Editar reserva",
        command=abrir_edicao,
        height=40,
        corner_radius=10,
        fg_color=COR_CARTAO,
        hover_color=COR_CARTAO_HOVER,
        text_color=COR_TEXTO,
        anchor="w"
    ).pack(
        pady=4,
        padx=20,
        fill="x"
        )

    ctk.CTkButton(
        frame_controles,
        text="🗑  Excluir reserva",
        command=abrir_exclusao,
        height=40,
        corner_radius=10,
        fg_color=COR_CARTAO,
        hover_color=COR_CARTAO_HOVER,
        text_color=COR_TEXTO,
        anchor="w"
    ).pack(
        pady=4,
        padx=20,
        fill="x"
)

    rodape = ctk.CTkFrame(
        frame_controles,
        fg_color="transparent"
    )

    rodape.pack(
        side="bottom",
        fill="x",
        pady=16,
        padx=20
    )

    rodape = ctk.CTkFrame(
        frame_controles,
        fg_color="transparent"
    )

    rodape.pack(
        side="bottom",
        fill="x",
        pady=16,
        padx=20
    )

    def logoff():
    
        login()

    ctk.CTkButton(
        rodape,
        text="🚪  Logoff",
        command=logoff,
        height=38,
        corner_radius=10,
        fg_color=COR_PERIGO,
        hover_color=COR_PERIGO_HOVER,
        font=("Segoe UI", 13, "bold")
    ).pack(
        fill="x",
        pady=(0, 10)
    )

    ctk.CTkLabel(
        rodape,
        text="LabBooking • v2.1",
        font=("Segoe UI", 10),
        text_color=COR_TEXTO_SUAVE
    ).pack(
        anchor="w"
    )
    # ==================================================
    # LOGOFF
    # ==================================================


    # ==================================================
    # PRIMEIRA RENDERIZAÇÃO
    # ==================================================

    renderizar_inicio(
        abas.tab("Início")
    )


# ==================================================
# INICIAR
# ==================================================

login()

janela.mainloop()