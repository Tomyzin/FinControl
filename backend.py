from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH


def cadastrar_salas():
    matriz = []
    qtd_salas = int(input("Quantas salas existem? "))

    for i in range(qtd_salas):

        nome = input("Nome da sala")
        aluguel = float(input("Valor do aluguel"))
        iptu = float(input("Valor do IPTU"))
        cpfl = float(input("Valor da CPFL"))

        linha = [nome, aluguel, iptu, cpfl, 0, 0, 0, 0]
        matriz.append(linha)

    return matriz


def adicionar_despesas_compartilhadas(matriz):

    qtd_salas = len(matriz)

    agua_total = float(input("Valor TOTAL da água"))
    limpeza_total = float(input("Valor TOTAL dos produtos de limpeza"))
    severina_total = float(input("Valor TOTAL da faxineira"))
    adriano_total = float(input("Valor TOTAL do faxineiro"))

    agua_div = agua_total / qtd_salas
    limpeza_div = limpeza_total / qtd_salas
    severina_div = severina_total / qtd_salas
    adriano_div = adriano_total / qtd_salas

    for linha in matriz:
        linha[4] = agua_div
        linha[5] = limpeza_div
        linha[6] = severina_div
        linha[7] = adriano_div


def mostrar_relatorio(matriz):
    print("\n=== RELATÓRIO FINAL ===")

    total_geral = 0

    for linha in matriz:
        total_sala = sum(linha[1:])
        total_geral += total_sala
        print(f"Sala: {linha[0]} | Total: R$ {total_sala:.2f}")

    print("_____________________________________")
    print(f"TOTAL GERAL DO PRÉDIO: R${total_geral:.2f}")
    
def salvar_historico(matriz, mes_referencia):
    with open("planilha.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"\n==============================\n")
        arquivo.write(f"PLANILHA - {mes_referencia}\n")
        arquivo.write(f"==============================\n\n")

        total_geral = 0

        total_aluguel = 0
        total_iptu = 0
        total_cpfl = 0
        total_agua = 0
        total_limpeza = 0
        total_severina = 0
        total_adriano = 0

        for linha in matriz:
            total_sala = sum(linha[1:])
            total_geral += total_sala

            total_aluguel += linha[1]
            total_iptu += linha[2]
            total_cpfl += linha[3]
            total_agua += linha[4]
            total_limpeza += linha[5]
            total_severina += linha[6]
            total_adriano += linha[7]

            arquivo.write(f"Sala: {linha[0]}\n")
            arquivo.write(f"  Aluguel: R$ {linha[1]:.2f}\n")
            arquivo.write(f"  IPTU: R${linha[2]:.2f}\n")
            arquivo.write(f"  CPFL: R${linha[3]:.2f}\n")
            arquivo.write(f"  Água: R${linha[4]:.2f}\n")
            arquivo.write(f"  Limpeza: R${linha[5]:.2f}\n")
            arquivo.write(f"  Severina: R${linha[6]:.2f}\n")
            arquivo.write(f"  Adriano: R${linha[7]:.2f}\n")
            arquivo.write(f"  TOTAL DA SALA: R${total_sala:.2f}\n")
            arquivo.write("---------------------------------\n")

        arquivo.write("\n=== TOTAIS POR CATEGORIA ===\n")
        arquivo.write(f"Total Aluguel: R${total_aluguel:.2f}\n")
        arquivo.write(f"Total IPTU: R${total_iptu:.2f}\n")
        arquivo.write(f"Total CPFL: R${total_cpfl:.2f}\n")
        arquivo.write(f"Total Água: R${total_agua:.2f}\n")
        arquivo.write(f"Total Limpeza: R${total_limpeza:.2f}\n")
        arquivo.write(f"Total Severina: R${total_severina:.2f}\n")
        arquivo.write(f"Total Adriano: R${total_adriano:.2f}\n")

        arquivo.write("\n==============================\n")
        arquivo.write(f"TOTAL GERAL DO PREDIO: R${total_geral:.2f}\n")
        arquivo.write("==============================\n\n")

    print("\nArquivo com as informacoes criado com sucesso!")
    
def gerar_word(matriz, mes_referencia):
    document = Document()

    titulo = document.add_heading(
        f"PLANILHA DE PAGAMENTOS REF {mes_referencia}",
        level=1
    )
    titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER

    document.add_paragraph("")

    colunas = [
        "Sala",
        "Aluguel",
        "IPTU",
        "CPFL",
        "Água",
        "Prod. Limp",
        "Faxineira",
        "Faxineiro",
        "Total"
    ]

    tabela = document.add_table(rows=1, cols=len(colunas))
    tabela.style = "Table Grid"

    for i, coluna in enumerate(colunas):
        tabela.rows[0].cells[i].text = coluna

    total_aluguel = 0
    total_iptu = 0
    total_cpfl = 0
    total_agua = 0
    total_limpeza = 0
    total_faxineira = 0
    total_faxineiro = 0
    total_geral = 0

    for linha in matriz:
        total_sala = sum(linha[1:])
        total_geral += total_sala

        total_aluguel += linha[1]
        total_iptu += linha[2]
        total_cpfl += linha[3]
        total_agua += linha[4]
        total_limpeza += linha[5]
        total_faxineira += linha[6]
        total_faxineiro += linha[7]

        row = tabela.add_row().cells
        row[0].text = linha[0]
        row[1].text = f"R${linha[1]:.2f}"
        row[2].text = f"R${linha[2]:.2f}"
        row[3].text = f"R${linha[3]:.2f}"
        row[4].text = f"R${linha[4]:.2f}"
        row[5].text = f"R${linha[5]:.2f}"
        row[6].text = f"R${linha[6]:.2f}"
        row[7].text = f"R${linha[7]:.2f}"
        row[8].text = f"R${total_sala:.2f}"

    row = tabela.add_row().cells
    row[0].text = "TOTAL"
    row[1].text = f"R${total_aluguel:.2f}"
    row[2].text = f"R${total_iptu:.2f}"
    row[3].text = f"R${total_cpfl:.2f}"
    row[4].text = f"R${total_agua:.2f}"
    row[5].text = f"R${total_limpeza:.2f}"
    row[6].text = f"R${total_faxineira:.2f}"
    row[7].text = f"R${total_faxineiro:.2f}"
    row[8].text = f"R${total_geral:.2f}"

    nome_arquivo = f"Planilha_{mes_referencia.replace('/', '_')}.docx"
    document.save(nome_arquivo)

    print(f"\nArquivo Word criado com sucesso: {nome_arquivo}")
    
def main():
    matriz = cadastrar_salas()
    adicionar_despesas_compartilhadas(matriz)
    mostrar_relatorio(matriz)
    mes_referencia = input("Digite o mês/ano de referência")
    salvar_historico(matriz, mes_referencia)
    gerar_word(matriz, mes_referencia)