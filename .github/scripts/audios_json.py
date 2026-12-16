#!/usr/bin/env python3
"""Copia os MP3 de recursos/tools/voices/audios para front-end/assets/audios e gera audios.json (título, tags, duração).

Uso (da raiz do projeto):  python3 .github/scripts/audios_json.py [--sem-copiar]
Os MP3 não vão para o git (.gitignore): ficam num release do GitHub (veja audios_release.sh); só o audios.json é versionado. Precisa do ffprobe (duração).
Não copia o MP3 solto da raiz do audios/ chamado direito-penal.mp3 (versão antiga de historias/direito-penal-v1.mp3).
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

ORIGEM = Path('recursos/tools/voices/audios')
DESTINO = Path('front-end/assets/audios')

MATERIA = {  # nome do arquivo -> (título da matéria, tags de lei)
    'direito-administrativo': ('Direito Administrativo', ['Lei 10.261/1968', 'Lei 8.429/1992']),
    'direito-constitucional': ('Direito Constitucional', ['Constituição Federal/1988']),
    'direito-penal': ('Direito Penal', ['Código Penal']),
    'direito-processual-civil': ('Direito Processual Civil', ['Código de Processo Civil']),
    'direito-processual-penal': ('Direito Processual Penal', ['Código de Processo Penal']),
    'legislacao-interna': ('Legislação Interna do TJ-SP', ['Resolução 850/2021', 'Resolução 963/2025', 'Normas da Corregedoria']),
    'direito': ('Direito integrado', ['Todas as matérias']),
    'mapa-direito': ('Mapa do Direito', ['Todas as matérias']),
}
ESTUDAR = {'1-historia-i': 'História I', '2-historia-ii': 'História II', '3-historia-iii': 'História III'}
SECOES = {'historias': 'Histórias de fixação', 'flash-cards': 'Flash cards', 'estudar': 'Questões para Estudar', 'contos': 'Só a narrativa (conto)'}
# arquivos soltos na raiz de audios/ que entram, e onde ficam
SOLTOS = {'direito-conto.mp3': ('contos', 'direito'), 'direito-penal-conto.mp3': ('contos', 'direito-penal')}


def duracao(mp3):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(mp3)], capture_output=True, text=True, check=True)
    return round(float(r.stdout.strip()))


def main():
    copiar = '--sem-copiar' not in sys.argv
    itens = []
    for sec in ('historias', 'flash-cards', 'estudar'):
        for f in sorted((ORIGEM / sec).glob('*.mp3')):
            itens.append((sec, f, f.stem.removesuffix('-v1')))
    for nome, (sec, chave) in SOLTOS.items():
        itens.append((sec, ORIGEM / nome, chave))
    saida = []
    for sec, f, chave in itens:
        rel = Path(sec) / (f.name if sec != 'contos' else f.name)
        destino = DESTINO / rel
        if copiar:
            destino.parent.mkdir(parents=True, exist_ok=True)
            if not destino.exists() or destino.stat().st_size != f.stat().st_size:
                shutil.copy2(f, destino)
        if sec == 'estudar':
            titulo, leis = f'Questões para Estudar: {ESTUDAR[chave]}', []
        else:
            mat, leis = MATERIA[chave]
            titulo = f'{SECOES[sec].split(" (")[0] if sec != "contos" else "Conto"}: {mat}'
        tags = [SECOES[sec]] + ([] if sec == 'estudar' else [MATERIA[chave][0]]) + leis
        saida.append({'id': f'{sec}-{chave}', 'titulo': titulo, 'arquivo': f'assets/audios/{rel.as_posix()}', 'asset': f'{sec}-{chave}.mp3', 'segundos': duracao(destino if destino.exists() else f), 'tags': tags})
    (DESTINO / 'audios.json').write_text(json.dumps(saida, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(saida)} áudios, {sum(a["segundos"] for a in saida) // 60} min; audios.json gravado')


main()
