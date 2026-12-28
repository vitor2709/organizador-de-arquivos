#!/usr/bin/env python3
"""
Organizador de arquivos por tipo.

Varre uma pasta e move cada arquivo para uma subpasta conforme a
extensão: Imagens, Documentos, Planilhas, Áudios, Vídeos, Compactados
ou Outros.

Uso:
    python3 organizador.py <pasta> [--simular]

    --simular   apenas mostra o que seria feito, sem mover nada.
"""

import argparse
import shutil
import sys
from pathlib import Path

# Mapa de extensões para a pasta de destino
CATEGORIAS = {
    "Imagens": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp"},
    "Documentos": {".pdf", ".doc", ".docx", ".txt", ".odt", ".rtf", ".md"},
    "Planilhas": {".xls", ".xlsx", ".csv", ".ods"},
    "Apresentacoes": {".ppt", ".pptx", ".odp"},
    "Audios": {".mp3", ".wav", ".ogg", ".flac", ".m4a"},
    "Videos": {".mp4", ".mkv", ".avi", ".mov", ".webm"},
    "Compactados": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Codigo": {".py", ".js", ".html", ".css", ".php", ".java", ".json"},
}

# Inverte o mapa: extensão -> categoria
EXTENSAO_PARA_CATEGORIA = {
    extensao: categoria
    for categoria, extensoes in CATEGORIAS.items()
    for extensao in extensoes
}


def categoria_do_arquivo(arquivo: Path) -> str:
    """Retorna a categoria de um arquivo a partir da extensão dele."""
    return EXTENSAO_PARA_CATEGORIA.get(arquivo.suffix.lower(), "Outros")


def destino_sem_conflito(pasta_destino: Path, nome: str) -> Path:
    """Se já existir arquivo com o mesmo nome, adiciona (1), (2), ..."""
    destino = pasta_destino / nome
    if not destino.exists():
        return destino

    base = Path(nome).stem
    extensao = Path(nome).suffix
    contador = 1
    while True:
        candidato = pasta_destino / f"{base} ({contador}){extensao}"
        if not candidato.exists():
            return candidato
        contador += 1


def organizar(pasta: Path, simular: bool = False) -> dict:
    """
    Organiza os arquivos da pasta. Retorna um resumo
    {categoria: quantidade_de_arquivos}.
    """
    if not pasta.is_dir():
        raise NotADirectoryError(f"Pasta não encontrada: {pasta}")

    resumo = {}

    for arquivo in sorted(pasta.iterdir()):
        # Ignora subpastas (inclusive as categorias já criadas)
        if not arquivo.is_file():
            continue
        # Ignora arquivos ocultos
        if arquivo.name.startswith("."):
            continue

        categoria = categoria_do_arquivo(arquivo)
        pasta_destino = pasta / categoria
        destino = destino_sem_conflito(pasta_destino, arquivo.name)

        if simular:
            print(f"[simulação] {arquivo.name} -> {categoria}/")
        else:
            pasta_destino.mkdir(exist_ok=True)
            shutil.move(str(arquivo), str(destino))
            print(f"{arquivo.name} -> {categoria}/")

        resumo[categoria] = resumo.get(categoria, 0) + 1

    return resumo


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Organiza os arquivos de uma pasta por tipo."
    )
    parser.add_argument("pasta", help="Pasta que será organizada")
    parser.add_argument(
        "--simular",
        action="store_true",
        help="Apenas mostra o que seria feito, sem mover os arquivos",
    )
    args = parser.parse_args()

    try:
        resumo = organizar(Path(args.pasta), simular=args.simular)
    except NotADirectoryError as erro:
        print(f"Erro: {erro}", file=sys.stderr)
        return 1

    if not resumo:
        print("Nenhum arquivo para organizar.")
        return 0

    total = sum(resumo.values())
    print("\nResumo:")
    for categoria in sorted(resumo):
        print(f"  {categoria}: {resumo[categoria]} arquivo(s)")
    print(f"  Total: {total} arquivo(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
