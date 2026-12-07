import unittest
from src.eda import indicadores
from src.gold import validar_publicacao

class TestGold(unittest.TestCase):
    def test_reconciliacao(self):
        base=[{"id_pokedex":1,"geracao":1,"representacoes":2,"representacoes_fracionarias":1.5},
              {"id_pokedex":2,"geracao":2,"representacoes":1,"representacoes_fracionarias":0.5}]
        e,g,l,r=indicadores(base)
        validar_publicacao(e,g,l,r,{"dim_especie":2,"ponte_carta_especie":3,"fato_carta":2})

    def test_contagem_divergente(self):
        e,g,l,r=indicadores([{"id_pokedex":1,"geracao":1,"representacoes":1,"representacoes_fracionarias":1}])
        with self.assertRaises(ValueError):
            validar_publicacao(e,g,l,r,{"dim_especie":1,"ponte_carta_especie":2,"fato_carta":1})
