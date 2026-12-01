Ejemplo funcionando del Reel "3 mejores iPhone" (v1).
Se corre desde una carpeta que tenga `dl/` (clips), `work/` y `fonts/use/` (Inter-SemiBold.ttf e Inter-Bold.ttf):
1. `python3 render_segs.py`: corta y procesa cada segmento (HDR→SDR, zoom).
2. Concatenar `work/seg/s*.mov` en `work/base.mov`.
3. `python3 build.py`: subtítulos ASS, títulos, efectos de sonido, voz a -15 LUFS y render final.
Los tiempos y textos están escritos a mano para este video. Copialo y adaptalo en cada video nuevo.
