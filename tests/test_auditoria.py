import unittest
from src.auditoria import auditar

class TestAuditoria(unittest.TestCase):
    def test_associacoes(self):
        especies = [{"id": "6"}, {"id": "643"}, {"id": "25"}]
        colecoes = [{"id": "sm10", "total": 3, "releaseDate": "2019/05/03"}]
        cartas = {"sm10": [
            {"id": "sm10-1", "number": "1", "supertype": "Pokémon", "nationalPokedexNumbers": [6, 643]},
            {"id": "sm10-2", "number": "2", "supertype": "Pokémon", "nationalPokedexNumbers": [9999]},
            {"id": "sm10-3", "number": "3", "supertype": "Trainer"}]}
        r = auditar(especies, colecoes, cartas)
        self.assertEqual(r["pokemon"], 2)
        self.assertEqual(r["associados"], 1)
        self.assertEqual(r["cartas_multiespecies"], 1)
        self.assertEqual(r["incidencias_provisorias"], 2)
        self.assertEqual(r["especies_sem_associacao_observada"], 1)
        self.assertEqual(r["problemas_por_tipo"], {"dex_invalido": 1})

    def test_duplicidade_e_ausencia(self):
        c = [{"id": "a", "total": 2, "releaseDate": "invalida"}]
        carta = {"id": "a-1", "number": "1", "supertype": "Pokémon"}
        r = auditar([{"id": "1"}], c, {"a": [carta, carta]})
        self.assertEqual(r["problemas_por_tipo"]["dex_ausente"], 2)
        self.assertEqual(r["problemas_por_tipo"]["id_carta_duplicado"], 1)
        self.assertEqual(r["problemas_por_tipo"]["chave_duplicada"], 1)
        self.assertEqual(r["problemas_por_tipo"]["data_invalida"], 1)

if __name__ == "__main__":
    unittest.main()
