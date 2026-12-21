# Lista de palabras del español adaptada de FrequencyWords (AlkiBook)

Este repositorio contiene **solo** una lista de palabras del español, adaptada de la obra FrequencyWords, y su licencia. La app AlkiBook para Android la usa para reconocer palabras partidas al importar libros. No contiene código ni otros materiales de AlkiBook.

*English summary: this repository only holds a Spanish word list adapted from FrequencyWords by Hermit Dave, as shipped inside the AlkiBook Android app. It is licensed under CC BY-SA 4.0. Changes: frequency counts removed, single-letter and non-letter entries removed, sorted by Unicode code point.*

## Archivo

`frequencywords/es_words_50k.txt`: 49.587 palabras, una por línea, UTF-8, fin de línea LF.
SHA-256: `e569f1a0b9882d049e1fb288aa645c989a48601d0562818d83623ef526ecf020` (ver `SHA256SUMS`).

La copia dentro de la app puede llevar fin de línea CRLF (Windows), según el equipo donde se compila. Con CRLF la huella es `530104e041c5134dcb4415a2b11c40401d985ac60c0f1b1fa05866b69b6887a4`. Las palabras y su orden son los mismos.

## Obra original

- Título: FrequencyWords
- Autor: Hermit Dave
- Fuente: https://github.com/hermitdave/FrequencyWords
- Archivo de origen: `content/2018/es/es_50k.txt`, commit `525f9b560de45753a5ea01069454e72e9aa541c6`, SHA-256 `dcff3ad4316192f4dc4ff7d26e637c6ff314ef1ca0f3f720c5649018a71056c0`
- Datos de partida, según el proyecto original: subtítulos de OpenSubtitles.org (corpus OpenSubtitles2018 de OPUS)
- Licencia del contenido original: Creative Commons Atribución-CompartirIgual 4.0 Internacional (CC BY-SA 4.0), https://creativecommons.org/licenses/by-sa/4.0/

La obra original se ofrece tal cual, sin garantías, como indican las secciones 5 y 6 de la licencia.

## Cambios

1. Se quitó el recuento de frecuencia de cada línea y se dejó solo la palabra.
2. Se quitaron las entradas de una sola letra y las que contienen algún carácter que no es letra (413 entradas en total).
3. Se ordenó la lista por código Unicode.

No se agregó ninguna palabra. `reproducir.py` aplica estos tres pasos al archivo de origen y comprueba las dos huellas.

## Licencia

La lista adaptada se distribuye bajo la misma licencia, **Creative Commons Atribución-CompartirIgual 4.0 Internacional (CC BY-SA 4.0)**. El texto completo está en `LICENSE` y en https://creativecommons.org/licenses/by-sa/4.0/legalcode.

Puedes copiarla, adaptarla y redistribuirla, también con fines comerciales, si reconoces a Hermit Dave como autor de FrequencyWords, indicas los cambios y compartes tus adaptaciones con la misma licencia. Esta adaptación no está respaldada por el autor original.
