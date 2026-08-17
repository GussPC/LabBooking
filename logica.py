import json
import os


from datetime import datetime, timedelta
from tkinter import messagebox



# ==================================================
# ARQUIVOS
# ==================================================


PASTA_BASE = os.path.dirname(
    os.path.abspath(__file__)
)


PASTA_LABBOOKING = os.path.join(
    PASTA_BASE,
    "labbooking"
)


os.makedirs(
    PASTA_LABBOOKING,
    exist_ok=True
)


ARQUIVO_RESERVAS = os.path.join(
    PASTA_LABBOOKING,
    "reservas.json"
)


ARQUIVO_USUARIOS = os.path.join(
    PASTA_LABBOOKING,
    "usuarios.json"
)



# ==================================================
# IDIOMA
# ==================================================


IDIOMA = "pt"


TEXTOS = {

    "pt": {
        "titulo":       "Reserva de laboratório",
        "usuario":      "Usuário",
        "selecione":    "Selecione a sala",
        "enviar":       "Enviar minha reserva",
        "pesquisar":    "Pesquisar horários livres",
        "visualizar":   "Visualizar reservas",
        "config":       "Configurações",
        "editar":       "Editar",
        "delete":       "Excluir",
        "enviado":      "Reserva enviada com sucesso!",
        "sucesso":      "Sucesso",
        "erro":         "Erro",
        "editada":      "Reserva editada com sucesso.",
        "excluida":     "Reserva excluída com sucesso.",
        "nao_encontrada": "Reserva não encontrada."
    },

    "en": {
        "titulo":       "Laboratory reservation",
        "usuario":      "User",
        "selecione":    "Select room",
        "enviar":       "Send my reservation",
        "pesquisar":    "Search available times",
        "visualizar":   "View reservations",
        "config":       "Settings",
        "editar":       "Edit",
        "delete":       "Delete",
        "enviado":      "Reservation successfully sent!",
        "sucesso":      "Success",
        "erro":         "Error",
        "editada":      "Reservation successfully edited.",
        "excluida":     "Reservation successfully deleted.",
        "nao_encontrada": "Reservation not found."
    }

}



def t(chave):

    return TEXTOS.get(
        IDIOMA,
        TEXTOS["pt"]
    ).get(
        chave,
        chave
    )



def definir_idioma(idioma):

    global IDIOMA

    if idioma in TEXTOS:
        IDIOMA = idioma



# ==================================================
# ARQUIVOS JSON
# ==================================================


def salvar_arquivo(arquivo, dados):

    try:
        pasta = os.path.dirname(arquivo)

        if pasta:
            os.makedirs(pasta, exist_ok=True)

        with open(arquivo, "w", encoding="utf-8") as f:
            json.dump(dados, f, indent=4, ensure_ascii=False)

        return True

    except (OSError, TypeError) as erro:
        print("Erro ao salvar arquivo:", erro)
        return False



def carregar_arquivo(arquivo, padrao):

    try:
        if not os.path.exists(arquivo):
            salvar_arquivo(arquivo, padrao)
            return padrao

        with open(arquivo, "r", encoding="utf-8") as f:
            dados = json.load(f)

        return dados

    except (json.JSONDecodeError, OSError):
        salvar_arquivo(arquivo, padrao)
        return padrao



# ==================================================
# RESERVAS
# ==================================================


def carregar_reservas():

    dados = carregar_arquivo(ARQUIVO_RESERVAS, [])

    if not isinstance(dados, list):
        dados = []
        salvar_arquivo(ARQUIVO_RESERVAS, dados)

    return dados



def salvar_reservas(reservas):

    return salvar_arquivo(ARQUIVO_RESERVAS, reservas)



# ==================================================
# USUÁRIOS
# ==================================================


def carregar_usuarios():

    padrao = {
        "admin": {
            "senha": "admin123",
            "admin": True
        }
    }

    dados = carregar_arquivo(ARQUIVO_USUARIOS, padrao)

    if not isinstance(dados, dict):
        dados = padrao
        salvar_arquivo(ARQUIVO_USUARIOS, dados)

    return dados



# ==================================================
# VALIDAÇÃO DE NOME
# ==================================================


def validar_nome(nome):

    nome = nome.strip()

    if not nome:
        return False

    if len(nome) > 50:
        return False

    for caractere in nome:
        if not (caractere.isalpha() or caractere in " -"):
            return False

    return True



# ==================================================
# FORMATAÇÃO DE DATA
# ==================================================


def formatar_data(campo):

    valor = campo.get()

    numeros = "".join(
        caractere for caractere in valor if caractere.isdigit()
    )

    numeros = numeros[:8]

    if len(numeros) > 4:
        resultado = numeros[:2] + "/" + numeros[2:4] + "/" + numeros[4:]
    elif len(numeros) > 2:
        resultado = numeros[:2] + "/" + numeros[2:]
    else:
        resultado = numeros

    if resultado != valor:
        campo.delete(0, "end")
        campo.insert(0, resultado)



# ==================================================
# FORMATAÇÃO DE HORA
# ==================================================


def formatar_hora(campo):

    valor = campo.get()

    numeros = "".join(
        caractere for caractere in valor if caractere.isdigit()
    )

    numeros = numeros[:4]

    if len(numeros) > 2:
        resultado = numeros[:2] + ":" + numeros[2:]
    else:
        resultado = numeros

    if resultado != valor:
        campo.delete(0, "end")
        campo.insert(0, resultado)



def formatar_hora_delete(event):

    campo = event.widget
    formatar_hora(campo)



# ==================================================
# CONVERSÕES
# ==================================================


def converter_data(data):

    try:
        return datetime.strptime(data, "%d/%m/%Y")
    except ValueError:
        return None



def converter_hora(hora):

    try:
        return datetime.strptime(hora, "%H:%M")
    except ValueError:
        return None



def minutos_hora(hora):

    horario = converter_hora(hora)

    if horario is None:
        return None

    return horario.hour * 60 + horario.minute



# ==================================================
# VALIDAÇÃO DE RESERVA
# ==================================================


def validar_reserva(
    nome, data, inicio, fim, sala,
    reservas, salas, reserva_atual=None
):

    nome = nome.strip()
    data = data.strip()
    inicio = inicio.strip()
    fim = fim.strip()
    sala = sala.strip()

    # NOME
    if not validar_nome(nome):
        return (False, "Informe um nome válido com até 50 caracteres.")

    # DATA
    data_convertida = converter_data(data)
    if data_convertida is None:
        return (False, "Informe uma data válida no formato DD/MM/AAAA.")

    # HORA INICIAL
    inicio_minutos = minutos_hora(inicio)
    if inicio_minutos is None:
        return (False, "Informe um horário inicial válido.")

    # HORA FINAL
    fim_minutos = minutos_hora(fim)
    if fim_minutos is None:
        return (False, "Informe um horário final válido.")

    if inicio_minutos >= fim_minutos:
        return (False, "O horário final deve ser maior que o inicial.")

    # SALA
    if sala not in salas:
        return (False, "Selecione uma sala válida.")

    # HORÁRIO DE FUNCIONAMENTO
    if inicio_minutos < 8 * 60 or fim_minutos > 22 * 60:
        return (False, "As reservas devem ocorrer entre 08:00 e 22:00.")

    # CONFLITOS
    for reserva in reservas:

        if reserva is reserva_atual:
            continue

        if reserva.get("data") != data:
            continue

        if reserva.get("sala") != sala:
            continue

        outro_inicio = minutos_hora(reserva.get("inicio", ""))
        outro_fim = minutos_hora(reserva.get("fim", ""))

        if outro_inicio is None or outro_fim is None:
            continue

        existe_conflito = (
            inicio_minutos < outro_fim
            and fim_minutos > outro_inicio
        )

        if existe_conflito:
            return (False, "A sala já está reservada nesse horário.")

    return (True, "")



# ==================================================
# ENVIAR RESERVA
# ==================================================


def enviar_reserva(
    nome, data, hora_inic, hora_fim, sala,
    lista, salas,
    listar_funcao=None, label_msg=None,
    caixa_reservas=None, mostrar_var=None
):

    nome_valor = nome.get().strip()
    data_valor = data.get().strip()
    inicio_valor = hora_inic.get().strip()
    fim_valor = hora_fim.get().strip()
    sala_valor = sala.get().strip()

    ok, erro = validar_reserva(
        nome_valor, data_valor, inicio_valor, fim_valor,
        sala_valor, lista, salas
    )

    if not ok:
        messagebox.showerror(t("erro"), erro)
        return False

    nova_reserva = {
        "nome":   nome_valor,
        "data":   data_valor,
        "inicio": inicio_valor,
        "fim":    fim_valor,
        "sala":   sala_valor
    }

    lista.append(nova_reserva)

    ordenar_reservas(lista)

    if not salvar_reservas(lista):
        lista.remove(nova_reserva)
        messagebox.showerror(
            t("erro"),
            "Não foi possível salvar a reserva."
        )
        return False

    # Atualização opcional de interface.
    if caixa_reservas is not None and listar_funcao is not None:
        try:
            listar_funcao(caixa_reservas, mostrar_var, lista, "normal")
        except Exception:
            pass

    if label_msg is not None:
        try:
            label_msg.pack(pady=10)
        except Exception:
            pass

    messagebox.showinfo(t("sucesso"), t("enviado"))

    # LIMPA OS CAMPOS
    nome.delete(0, "end")
    hora_inic.delete(0, "end")
    hora_fim.delete(0, "end")
    sala.set(t("selecione"))

    return True



# ==================================================
# ORDENAÇÃO
# ==================================================


def chave_reserva(reserva):

    try:
        data = datetime.strptime(reserva["data"], "%d/%m/%Y")
        hora = datetime.strptime(reserva["inicio"], "%H:%M")

        return (
            data.year, data.month, data.day,
            hora.hour, hora.minute
        )

    except (KeyError, ValueError, TypeError):
        return (9999, 12, 31, 23, 59)



def ordenar_reservas(reservas):

    reservas.sort(key=chave_reserva)
    return reservas



# ==================================================
# LISTAGEM TRADICIONAL
# ==================================================


def listar_reservas(caixa, mostrar, lista, ordem="normal"):

    if caixa is None:
        return

    caixa.configure(state="normal")
    caixa.delete("1.0", "end")

    reservas = list(lista)
    ordenar_reservas(reservas)

    if ordem == "inversa":
        reservas.reverse()

    if not reservas:
        caixa.insert("end", "Nenhuma reserva cadastrada.")
        caixa.configure(state="disabled")
        return

    for reserva in reservas:
        texto = (
            f"Professor: {reserva.get('nome', '')}\n"
            f"Data: {reserva.get('data', '')}\n"
            f"Sala: {reserva.get('sala', '')}\n"
            f"Horário: {reserva.get('inicio', '')} - "
            f"{reserva.get('fim', '')}\n\n"
        )
        caixa.insert("end", texto)

    caixa.configure(state="disabled")



# ==================================================
# RESERVAS POR DATA
# ==================================================


def reservas_do_dia(lista, data):

    reservas = [
        reserva for reserva in lista
        if reserva.get("data") == data
    ]

    def chave_hora(reserva):
        minutos = minutos_hora(reserva.get("inicio", "00:00"))
        if minutos is None:
            return 9999
        return minutos

    reservas.sort(key=chave_hora)

    return reservas



# ==================================================
# CALENDÁRIO DE RESERVAS
# ==================================================


def obter_dias_calendario(lista, quantidade=None):
    """
    Retorna TODOS os dias que possuem reservas (passado + futuro),
    ordenados cronologicamente.

    >>> CORREÇÃO PRINCIPAL <<<
    Antes esta função gerava apenas os próximos 14 dias a partir de hoje,
    escondendo o passado e limitando o futuro. Agora ela lê a `lista`
    inteira e devolve cada dia que possui pelo menos uma reserva, sem
    qualquer limite de período.

    O parâmetro `quantidade` é mantido só por compatibilidade com quem
    ainda chame com argumento posicional — ele é ignorado.
    """

    datas_unicas = set()

    for reserva in lista:
        try:
            data = datetime.strptime(
                reserva["data"],
                "%d/%m/%Y"
            ).replace(
                hour=0,
                minute=0,
                second=0,
                microsecond=0
            )
            datas_unicas.add(data)
        except (KeyError, ValueError, TypeError):
            continue

    dias = []

    for data in sorted(datas_unicas):
        data_texto = data.strftime("%d/%m/%Y")

        reservas = reservas_do_dia(lista, data_texto)

        dias.append({
            "data":     data,
            "texto":    data_texto,
            "reservas": reservas
        })

    return dias



def nome_dia_semana(data):

    nomes = [
        "segunda-feira",
        "terça-feira",
        "quarta-feira",
        "quinta-feira",
        "sexta-feira",
        "sábado",
        "domingo"
    ]

    return nomes[data.weekday()]



def formatar_dia_calendario(data):

    return (
        data.strftime("%d/%m/%Y")
        + " • "
        + nome_dia_semana(data)
    )



# ==================================================
# DETALHES DO DIA
# ==================================================


def detalhes_do_dia(lista, data):

    reservas = reservas_do_dia(lista, data)

    linhas = []

    for reserva in reservas:
        linhas.append(
            f"{reserva.get('inicio', '')} - "
            f"{reserva.get('fim', '')}   |   "
            f"{reserva.get('sala', '')}   |   "
            f"{reserva.get('nome', '')}"
        )

    return linhas



# ==================================================
# HORÁRIOS LIVRES
# ==================================================


def calcular_horarios_livres(data, sala, lista):

    reservas = reservas_do_dia(lista, data)

    reservas_sala = [
        reserva for reserva in reservas
        if reserva.get("sala") == sala
    ]

    intervalos = []

    for reserva in reservas_sala:
        inicio = minutos_hora(reserva.get("inicio", ""))
        fim = minutos_hora(reserva.get("fim", ""))

        if inicio is not None and fim is not None:
            intervalos.append((inicio, fim))

    intervalos.sort()

    livres = []
    inicio_dia = 8 * 60
    fim_dia = 22 * 60
    atual = inicio_dia

    for inicio, fim in intervalos:
        if inicio > atual:
            livres.append((atual, inicio))
        if fim > atual:
            atual = fim

    if atual < fim_dia:
        livres.append((atual, fim_dia))

    return livres



def minutos_para_hora(minutos):

    horas = minutos // 60
    mins = minutos % 60

    return f"{horas:02d}:{mins:02d}"



def texto_intervalos(intervalos):

    if not intervalos:
        return "Sem horários livres."

    return ", ".join(
        f"{minutos_para_hora(inicio)} - {minutos_para_hora(fim)}"
        for inicio, fim in intervalos
    )



# ==================================================
# CALENDÁRIO DE HORÁRIOS LIVRES
# ==================================================


def obter_horarios_livres_calendario(lista, salas, quantidade=14):
    """
    Continua gerando os próximos `quantidade` dias a partir de hoje.

    Diferente do calendário de RESERVAS (que agora mostra passado +
    futuro), a pesquisa de horários livres só faz sentido para o futuro,
    então mantivemos este comportamento intacto.
    """

    hoje = datetime.now().replace(
        hour=0, minute=0, second=0, microsecond=0
    )

    dias = []

    for numero in range(quantidade):

        data = hoje + timedelta(days=numero)
        data_texto = data.strftime("%d/%m/%Y")

        dados_salas = []

        for sala in salas:
            intervalos = calcular_horarios_livres(data_texto, sala, lista)

            dados_salas.append({
                "sala":       sala,
                "intervalos": intervalos,
                "texto":      texto_intervalos(intervalos)
            })

        dias.append({
            "data":       data,
            "texto":      data_texto,
            "dia_semana": nome_dia_semana(data),
            "salas":      dados_salas
        })

    return dias



# ==================================================
# PESQUISA TRADICIONAL DE DIAS LIVRES
# ==================================================


def pesquisar_dias_livres(caixa, lista, salas):

    if caixa is None:
        return

    caixa.configure(state="normal")
    caixa.delete("1.0", "end")

    dias = obter_horarios_livres_calendario(lista, salas, 14)

    caixa.insert("end", "HORÁRIOS DISPONÍVEIS\n\n")

    for dia in dias:

        caixa.insert(
            "end",
            f"{dia['texto']} ({dia['dia_semana']})\n"
        )

        for sala in dia["salas"]:
            caixa.insert(
                "end",
                f"  {sala['sala']}: {sala['texto']}\n"
            )

        caixa.insert("end", "\n")

    caixa.configure(state="disabled")



# ==================================================
# RESERVAS DO PROFESSOR
# ==================================================


def mostrar_reservas_professor(nome, caixa, lista):

    nome_valor = nome.get().strip().lower()

    caixa.configure(state="normal")
    caixa.delete("1.0", "end")

    reservas = [
        reserva for reserva in lista
        if reserva.get("nome", "").strip().lower() == nome_valor
    ]

    ordenar_reservas(reservas)

    if not reservas:
        caixa.insert("end", "Nenhuma reserva encontrada.")

    else:
        for reserva in reservas:
            caixa.insert(
                "end",
                f"{reserva.get('data', '')} | "
                f"{reserva.get('inicio', '')} - "
                f"{reserva.get('fim', '')} | "
                f"{reserva.get('sala', '')}\n"
            )

    caixa.configure(state="disabled")