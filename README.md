# 🗂️ Organizador de Arquivos

Script em **Python** que organiza uma pasta bagunçada: move cada arquivo para uma subpasta conforme o tipo dele.

| Pasta criada | Extensões |
|---|---|
| `Imagens` | jpg, jpeg, png, gif, webp, svg, bmp |
| `Documentos` | pdf, doc, docx, txt, odt, rtf, md |
| `Planilhas` | xls, xlsx, csv, ods |
| `Apresentacoes` | ppt, pptx, odp |
| `Audios` | mp3, wav, ogg, flac, m4a |
| `Videos` | mp4, mkv, avi, mov, webm |
| `Compactados` | zip, rar, 7z, tar, gz |
| `Codigo` | py, js, html, css, php, java, json |
| `Outros` | qualquer outra extensão |

## Como rodar

Requer Python 3.8 ou superior. Não usa nenhuma biblioteca externa.

```bash
# organizar a pasta Downloads
python3 organizador.py ~/Downloads

# apenas simular, sem mover nada (recomendado na primeira vez)
python3 organizador.py ~/Downloads --simular
```

## Exemplo de saída

```
foto.jpg -> Imagens/
curriculo.pdf -> Documentos/
planilha.xlsx -> Planilhas/
musica.mp3 -> Audios/

Resumo:
  Audios: 1 arquivo(s)
  Documentos: 1 arquivo(s)
  Imagens: 1 arquivo(s)
  Planilhas: 1 arquivo(s)
  Total: 4 arquivo(s)
```

## Cuidados que o script toma

- **Não sobrescreve** arquivos: se já existir um com o mesmo nome, o novo vira `nome (1).ext`, `nome (2).ext` etc.
- Ignora subpastas e arquivos ocultos.
- Modo `--simular` mostra tudo antes de mover qualquer arquivo.

## O que pratiquei aqui

Manipulação de arquivos com `pathlib`, dicionários e conjuntos, `argparse` para a linha de comando e tratamento de erros.
