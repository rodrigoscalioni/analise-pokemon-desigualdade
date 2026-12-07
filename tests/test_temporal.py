import unittest
from datetime import date
from src.temporal import expandir_coortes, ajuste, contar_janela, intervalo, diagnostico_datas, colecao_promocional

class TestTemporal(unittest.TestCase):
    def test_coortes(self):
        c={"coortes":[{"de":1,"ate":2,"data":"2000-01-01"}]}
        self.assertEqual(len(expandir_coortes(c,[1,2])),2)
        with self.assertRaises(ValueError):
            expandir_coortes(c,[1,2,3])

    def test_antecipacao_e_zero(self):
        s=[{"id_pokedex":1,"nome":"A","geracao":1},{"id_pokedex":2,"nome":"B","geracao":2}]
        eventos=[({"id_pokedex":1,"id_colecao":"a"},date(2000,1,1),date(2000,1,2)),
                 ({"id_pokedex":1,"id_colecao":"b"},date(2001,1,2),date(2001,1,3))]
        r,a=ajuste(s,eventos,{1:date(2001,1,1),2:date(2001,1,1)},date(2000,1,1),date(2003,1,1))
        self.assertEqual(r[0]["antecipacoes"],1)
        self.assertEqual(r[0]["representacoes_sem_antecipacao"],1)
        self.assertEqual(r[1]["iria_coorte"],0)
        self.assertEqual(len(a),1)
        _,_,res,_=contar_janela(s,eventos,date(2000,1,1),date(2003,1,1),["a"])
        self.assertEqual(res["incidencias"],1)

    def test_ano_corrigido(self):
        self.assertEqual(intervalo({"precisao_temporal":"ano_corrigido","ano_lancamento":2000}),
                         (date(2000,1,1),date(2001,1,1)))

    def test_diagnostico_data_promocional(self):
        s=[{"id_pokedex":1,"nome":"A"}]
        e={"id_pokedex":1,"id_carta":"p-1","nome_carta":"A","id_colecao":"p",
           "nome_colecao":"Black Star Promos","colecao_promocional":True}
        linhas=diagnostico_datas(s,[(e,date(2000,1,1),date(2000,1,2))],
                                {1:date(2001,1,1)},date(1999,1,1))
        self.assertEqual(len(linhas),1)
        self.assertTrue(linhas[0]["antecipacao"])
        self.assertTrue(colecao_promocional("Black Star Promos"))
        self.assertFalse(colecao_promocional("Base Set"))
