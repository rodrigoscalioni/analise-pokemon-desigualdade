// Exporta os módulos da versão congelada do TCGdex, sem consultar a API pública.
import { readdir, mkdir, writeFile } from "node:fs/promises";
import { join, resolve, relative, basename } from "node:path";
import { pathToFileURL } from "node:url";

const raiz = resolve(process.argv[2]);
const saida = resolve(process.argv[3]);
const data = join(raiz, "data");
const mod = async (p) => (await import(pathToFileURL(p).href)).default;
const arquivos = async (p) => (await readdir(p, {withFileTypes: true})).sort((a,b) => a.name.localeCompare(b.name, "en"));
const colecoes = [], cartas = [], excluidos = {pocket: 0, sem_ingles: 0};
for (const serie of await arquivos(data)) {
  if (!serie.isDirectory()) continue;
  const pasta = join(data, serie.name);
  const entradas = await arquivos(pasta);
  for (const entrada of entradas) {
    if (!entrada.isFile() || !entrada.name.endsWith(".ts") || entrada.name.endsWith(".d.ts")) continue;
    const p = join(pasta, entrada.name);
    const set = await mod(p);
    if (!set?.id || !set?.serie?.id) throw new Error("Coleção inválida: " + p);
    if (set.serie.id === "tcgp") { excluidos.pocket++; continue; }
    if (!set.name?.en || !set.serie.name?.en) { excluidos.sem_ingles++; continue; }
    colecoes.push({id: set.id, name: set.name.en, serie: set.serie.id,
      releaseDate: typeof set.releaseDate === "string" ? set.releaseDate : set.releaseDate?.en ?? null,
      official: set.cardCount?.official ?? null, origem: relative(raiz,p)});
  }
  for (const entrada of entradas) {
    if (!entrada.isDirectory()) continue;
    const dir = join(pasta, entrada.name);
    for (const f of await arquivos(dir)) {
      if (!f.isFile() || !f.name.endsWith(".ts") || f.name.endsWith(".d.ts")) continue;
      const p = join(dir, f.name);
      const c = await mod(p);
      if (!c?.set?.id || !c.set.serie?.id || !c.category) throw new Error("Carta inválida: " + p);
      if (c.set.serie.id === "tcgp" || !c.name?.en || !c.set.name?.en || !c.set.serie.name?.en) continue;
      const localId = basename(f.name, ".ts");
      cartas.push({id: c.set.id + "-" + localId, localId, setId: c.set.id,
        name: c.name.en, category: c.category, dexId: c.dexId ?? null,
        cameoDexIds: c.cameoDexIds ?? null, rarity: c.rarity ?? null,
        variants: c.variants ?? null, origem: relative(raiz,p)});
    }
  }
}
if (!cartas.length || !colecoes.length) throw new Error("Exportação vazia");
await mkdir(saida,{recursive:true});
await writeFile(join(saida,"catalogo.json"), JSON.stringify({colecoes,cartas,excluidos},null,2)+"\n");
console.log(JSON.stringify({colecoes:colecoes.length,cartas:cartas.length,excluidos}));
