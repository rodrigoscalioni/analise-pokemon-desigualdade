import unittest
from src.eda import indicadores

class TestEDA(unittest.TestCase):
    def test_igualdade(self):
        r,g,l,s = indicadores([{"id_pokedex":i,"geracao":1,"representacoes":2} for i in range(3)])
        self.assertAlmostEqual(s["gini"],0)
        self.assertEqual([x["ranking"] for x in r],[1,1,1])
        self.assertEqual(s["concentracao"][0]["especies_com_empates"],3)
        self.assertTrue(all(x["iri"]==1 for x in r))

    def test_concentracao_com_zero(self):
        r,g,l,s = indicadores([{"id_pokedex":1,"geracao":1,"representacoes":4},
                                {"id_pokedex":2,"geracao":2,"representacoes":0}])
        self.assertAlmostEqual(s["gini"],.5)
        self.assertEqual(r[0]["iri"],2)
        self.assertIsNone(r[1]["irg"])
        self.assertEqual(s["especies_sem_cartas"],1)
        self.assertEqual(l[-1]["proporcao_representacoes"],1)
        self.assertEqual(g[0]["ir"],2)
        self.assertEqual(g[1]["ir"],0)
