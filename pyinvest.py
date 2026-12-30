# Alexandre Davison

import random
import datetime
import statistics


def converter_taxa(taxa_anual):
    return (1 + taxa_anual) ** (1/12) - 1


def validar_dados(capital, aporte, meses):
    if capital <= 0 or aporte < 0 or meses <= 0:
        print("Erro: valores inválidos.")
        exit()


def total_investido(capital, aporte, meses):
    return capital + (aporte * meses)


def calcular_montante(capital, aporte, taxa, meses):
    if taxa == 0:
        return total_investido(capital, aporte, meses)

    montante = capital * ((1 + taxa) ** meses)
    montante_aportes = aporte * (((1 + taxa) ** meses - 1) / taxa)
    return montante + montante_aportes


def calcular_cdb(capital, aporte, taxa, meses):
    bruto = calcular_montante(capital, aporte, taxa, meses)
    investido = total_investido(capital, aporte, meses)
    lucro = bruto - investido

    dias = meses * 30

    if dias <= 180:
        ir = 0.225
    elif dias <= 360:
        ir = 0.20
    elif dias <= 720:
        ir = 0.175
    else:
        ir = 0.15

    imposto = lucro * ir
    return bruto - imposto


def calcular_lci(capital, aporte, taxa, meses):
    return calcular_montante(capital, aporte, taxa, meses)


def calcular_poupanca(capital, aporte, meses):
    taxa = 0.005
    return calcular_montante(capital, aporte, taxa, meses)


def calcular_fii(capital, aporte, taxa, meses):
    base1 = calcular_montante(capital, aporte, taxa, meses) * (1 + random.uniform(-0.03, 0.03))
    base2 = calcular_montante(capital, aporte, taxa, meses) * (1 + random.uniform(-0.03, 0.03))
    base3 = calcular_montante(capital, aporte, taxa, meses) * (1 + random.uniform(-0.03, 0.03))
    base4 = calcular_montante(capital, aporte, taxa, meses) * (1 + random.uniform(-0.03, 0.03))
    base5 = calcular_montante(capital, aporte, taxa, meses) * (1 + random.uniform(-0.03, 0.03))

    valores = [base1, base2, base3, base4, base5]

    media = statistics.mean(valores)
    mediana = statistics.median(valores)
    desvio = statistics.stdev(valores)

    return media, mediana, desvio


def formatar(valor):
    # 1,234.56 -> 1.234,56 (sem depender do idioma instalado no sistema)
    texto = f"{valor:,.2f}"
    return "R$ " + texto.replace(",", "_").replace(".", ",").replace("_", ".")


def calcular_datas(meses):
    hoje = datetime.date.today()
    resgate = hoje + datetime.timedelta(days=meses * 30)
    return hoje, resgate


def barra(valor, maior):
    tamanho = int((valor / maior) * 50)
    return "█" * tamanho


def gerar_relatorio(capital, aporte, meses, cdi, pct_cdb, pct_lci, fii_taxa, meta):
    validar_dados(capital, aporte, meses)

    cdi_mensal = converter_taxa(cdi / 100)

    taxa_cdb = cdi_mensal * (pct_cdb / 100)
    taxa_lci = cdi_mensal * (pct_lci / 100)
    taxa_fii = fii_taxa / 100

    investido = total_investido(capital, aporte, meses)

    cdb = calcular_cdb(capital, aporte, taxa_cdb, meses)
    lci = calcular_lci(capital, aporte, taxa_lci, meses)
    poup = calcular_poupanca(capital, aporte, meses)
    fii_media, fii_mediana, fii_desvio = calcular_fii(capital, aporte, taxa_fii, meses)

    hoje, resgate = calcular_datas(meses)

    maior = max(cdb, lci, poup, fii_media)

    print("\n==================== PYINVEST ====================")
    print(f"RELATÓRIO PYINVEST - {hoje.strftime('%d/%m/%Y')}")
    print(f"Data estimada de resgate: {resgate.strftime('%d/%m/%Y')}")
    print(f"Total investido: {formatar(investido)}")
    print("--------------------------------------------------")

    print(f"CDB        : {formatar(cdb)}")
    print(f"Gráfico    : {barra(cdb, maior)}")

    print(f"LCI/LCA    : {formatar(lci)}")
    print(f"Gráfico    : {barra(lci, maior)}")

    print(f"Poupança   : {formatar(poup)}")
    print(f"Gráfico    : {barra(poup, maior)}")

    print(f"FII (Média): {formatar(fii_media)}")
    print(f"Gráfico    : {barra(fii_media, maior)}")

    print("--------------------------------------------------")
    print(f"Estatísticas FII (Mediana): {formatar(fii_mediana)}")
    print(f"Desvio Padrão FII: {formatar(fii_desvio)}")

    if fii_media >= meta or cdb >= meta or lci >= meta or poup >= meta:
        print("Meta atingida? Sim")
    else:
        print("Meta atingida? Não")

    melhor = max(cdb, lci, poup, fii_media)

    if melhor == cdb:
        nome = "CDB"
    elif melhor == lci:
        nome = "LCI/LCA"
    elif melhor == poup:
        nome = "Poupança"
    else:
        nome = "FII (Média)"

    print(f"\nMelhor opção: {nome} com {formatar(melhor)}")


def main():
    capital = float(input("Capital inicial (R$): "))
    aporte = float(input("Aporte mensal (R$): "))
    meses = int(input("Prazo (meses): "))
    cdi = float(input("CDI anual (%): "))
    pct_cdb = float(input("Percentual CDI no CDB (%): "))
    pct_lci = float(input("Percentual CDI na LCI (%): "))
    fii = float(input("Rentabilidade mensal do FII (%): "))
    meta = float(input("Meta financeira (R$): "))

    gerar_relatorio(capital, aporte, meses, cdi, pct_cdb, pct_lci, fii, meta)


if __name__ == "__main__":
    main()
