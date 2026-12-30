import random
import unittest

import pyinvest


class TestPyInvest(unittest.TestCase):
    def test_taxa_mensal_composta_volta_para_a_anual(self):
        mensal = pyinvest.converter_taxa(0.12)
        self.assertAlmostEqual((1 + mensal) ** 12 - 1, 0.12)

    def test_montante_com_aportes(self):
        # 1000 -> 1100 + 100 -> 1210 + 110 + 100
        self.assertAlmostEqual(pyinvest.calcular_montante(1000, 100, 0.10, 2), 1420)

    def test_taxa_zero_devolve_o_total_investido(self):
        self.assertEqual(pyinvest.calcular_montante(1000, 100, 0, 12), 2200)

    def test_ir_do_cdb_cai_com_o_prazo(self):
        for meses, aliquota in [(6, 0.225), (12, 0.20), (24, 0.175), (25, 0.15)]:
            with self.subTest(meses=meses):
                bruto = pyinvest.calcular_montante(1000, 0, 0.01, meses)
                esperado = bruto - (bruto - 1000) * aliquota
                self.assertAlmostEqual(pyinvest.calcular_cdb(1000, 0, 0.01, meses), esperado)

    def test_lci_nao_paga_ir(self):
        lci = pyinvest.calcular_lci(1000, 0, 0.01, 12)
        self.assertGreater(lci, pyinvest.calcular_cdb(1000, 0, 0.01, 12))

    def test_fii_varia_no_maximo_tres_por_cento(self):
        random.seed(1)
        base = pyinvest.calcular_montante(1000, 100, 0.008, 12)
        media, mediana, desvio = pyinvest.calcular_fii(1000, 100, 0.008, 12)
        self.assertLessEqual(abs(media / base - 1), 0.03)
        self.assertLessEqual(abs(mediana / base - 1), 0.03)
        self.assertGreater(desvio, 0)

    def test_formato_brasileiro(self):
        self.assertEqual(pyinvest.formatar(1234567.8), "R$ 1.234.567,80")

    def test_dados_invalidos_encerram(self):
        with self.assertRaises(SystemExit):
            pyinvest.validar_dados(0, 100, 12)


if __name__ == "__main__":
    unittest.main()
