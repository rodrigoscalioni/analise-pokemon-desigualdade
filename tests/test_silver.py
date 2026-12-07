import tempfile
import unittest
from pathlib import Path
import duckdb
from src.silver import montar_tabelas, materializar

class TestSilver(unittest.TestCase):
    def test_modelo_e_parquet(self):
        especies = [{"id": str(i), "identifier": n.lower(), "generation_id": "1",
                    "is_legendary": "0", "is_mythical": "0"} for i,n in [(6,"Charizard"),(25,"Pikachu"),(151,"Mew")]]
        nomes = [{"pokemon_species_id": e["id"], "local_language_id": "9", "name": e["identifier"].title()} for e in especies]
        c = {"colecoes": [{"id": "a", "name": "A", "serie": "base", "releaseDate": "1999-01-09",
                          "official": 2, "origem": "a.ts"}],
             "cartas": [{"id": "a-1", "setId": "a", "localId": "1", "name": "Dupla", "category": "Pokemon",
                         "dexId": [6,25], "cameoDexIds": [151], "origem": "a/1.ts"},
                        {"id":"a-2", "category":"Trainer"}]}
        linhas = montar_tabelas(especies, nomes, c)
        self.assertEqual(len(linhas["ponte_carta_especie"]), 2)
        with tempfile.TemporaryDirectory() as d:
            r = materializar(linhas, Path(d))
            self.assertEqual(r["especies_sem_cartas"], 1)
            with duckdb.connect() as con:
                self.assertEqual(con.execute("SELECT sum(peso_representacao) FROM read_parquet(?)",
                    [str(Path(d)/"ponte_carta_especie.parquet")]).fetchone()[0], 1)
    def test_sem_associacao_falha(self):
        with self.assertRaises(ValueError):
            montar_tabelas([], [], {"colecoes":[{"id":"a","name":"A","serie":"s","releaseDate":None,
                "official":1,"origem":"a.ts"}], "cartas":[{"id":"a-1","setId":"a","localId":"1",
                "name":"X","category":"Pokemon","origem":"a/1.ts","dexId":None}]})
