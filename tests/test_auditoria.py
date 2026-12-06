import unittest
from src.auditoria import auditar, candidatos_dex, corrigir_catalogo

class TestAuditoria(unittest.TestCase):
    def test_associacoes(self):
        especies = [{"id": "6"}, {"id": "643"}, {"id": "25"}]
        colecoes = [{"id": "sm10", "official": 3, "releaseDate": "2019/05/03"}]
        cartas = {"sm10": [
            {"id": "sm10-1", "localId": "1", "category": "Pokemon", "dexId": [6, 643], "cameoDexIds": [25]},
            {"id": "sm10-2", "localId": "2", "category": "Pokemon", "dexId": [9999]},
            {"id": "sm10-3", "localId": "3", "category": "Trainer"}]}
        r = auditar(especies, colecoes, cartas)
        self.assertEqual(r["pokemon"], 2)
        self.assertEqual(r["associados"], 1)
        self.assertEqual(r["cartas_multiespecies"], 1)
        self.assertEqual(r["incidencias_provisorias"], 2)
        self.assertEqual(r["especies_sem_associacao_observada"], 1)
        self.assertEqual(r["problemas_por_tipo"], {"dex_invalido": 1})

    def test_candidatos_sem_imputacao(self):
        nomes = [{"name": "Charizard", "local_language_id": "9", "pokemon_species_id": "6"}]
        cartas = [{"id": "a-1", "name": "Mega Charizard ex", "category": "Pokemon", "dexId": None},
                  {"id": "a-2", "name": "Charizard", "category": "Pokemon"},
                  {"id": "a-3", "name": "Charizard & Outro", "category": "Pokemon"}]
        r = candidatos_dex(cartas, nomes)
        self.assertEqual([c["dex_candidato"] for c in r], [[6], [6], []])
        self.assertIsNone(cartas[0]["dexId"])

    def test_correcao_preserva_origem(self):
        origem = {"cartas": [{"id": "a-1", "name": "Heat Rotom ex", "category": "Pokemon", "dexId": None}]}
        regras = {"dex": [{"id": "a-1", "nome": "Heat Rotom ex", "dexId": [479], "metodo": "revisao"}], "ano": []}
        r = corrigir_catalogo(origem, regras, [{"id": "479"}])
        self.assertIsNone(origem["cartas"][0]["dexId"])
        self.assertEqual(r["cartas"][0]["dexId"], [479])
        self.assertIsNone(r["cartas"][0]["dexId_original"])
        regras["dex"][0]["nome"] = "Outro"
        with self.assertRaises(ValueError):
            corrigir_catalogo(origem, regras, [{"id": "479"}])

    def test_duplicidade_e_ausencia(self):
        c = [{"id": "a", "official": 2, "releaseDate": "invalida"}]
        carta = {"id": "a-1", "localId": "1", "category": "Pokemon"}
        r = auditar([{"id": "1"}], c, {"a": [carta, carta]})
        self.assertEqual(r["problemas_por_tipo"]["dex_ausente"], 2)
        self.assertEqual(r["problemas_por_tipo"]["id_carta_duplicado"], 1)
        self.assertEqual(r["problemas_por_tipo"]["chave_duplicada"], 1)
        self.assertEqual(r["problemas_por_tipo"]["data_invalida"], 1)

if __name__ == "__main__":
    unittest.main()
