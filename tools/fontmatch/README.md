# fontmatch - find OUR fonts closest to one of HIS fonts (Dec 10, Moshe: "this font is not close similar to his")

1. Open his card in the built-in browser (ihopetoseeyou.com/card/<id>). Read the text layer: every line's font-family, size and
   position is in the page (see RULES.md L136 for the JavaScript). His fonts are loaded in that page, so draw a sample on a
   canvas there and return it as 'IMGDATA:' + canvas.toDataURL('image/png') (the tool saves big results to a file).
   Samples used so far: headline 'שמחת תנאים' 160px on 1400x260; body 'ביום א׳ פרשת מקץ' 90px on 1600x130.
2. Decode the PNG to his_<role>.png (never commit it - his letters are not ours).
3. Render the SAME text in every catalog font that has those letters:
     python3 tools/fontmatch/render.py "<text>" <px> <W> <H> <outdir> "<letters needed>"
4. Rank:   python3 tools/fontmatch/score.py his_<role>.png <outdir> 20      (shape correlation, width and weight)
5. LOOK:   python3 tools/fontmatch/sheet.py <outdir> his_<role>.png <outdir>/top.json sheet.png
   The score is only a first sort - the eye decides (scripts and brushes score badly).
Found so far: BAHaYetzira (headline tcs-025) -> Keter YG Bold; FbOriya bold -> Hadassah Bold; LiaSgula brush (tbs-055) -> Lulav CLM;
FbAstrobol medium -> Noa Shalev Regular, light -> Keter YG Medium; LiaAnita handwriting signature -> NONE close (our MZ Ktav/Hand
are upright print script) - Moshe will have the font creator make a calligraphy font; until then MZ Ktav 21.
