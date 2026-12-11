# Known limitations (1.1.0)

- **Unhinted.** The fonts carry no TrueType hinting. On Windows at small pixel sizes (about 10–16 px)
  horizontal strokes may look less crisp than in a hinted font; Bitig UI is the most affected. Hinting is planned for a later version.
- **Two marks below.** Sequences of two combining marks below the same letter (for example U+0326 with
  U+0327 or U+0328) can overlap. Such sequences are not used in the supported languages.
- **Scripts.** Latin and Cyrillic only. The historical Old Turkic script (U+10C00–U+10C4F) is not included;
  it is planned as a separate project.
- **Styles.** Static fonts only: no variable font, no italics.
- **Design.** Straight segments only, by design. Round letterforms are rendered as angular polygons;
  this is intentional.
- **Older Word documents.** If characters that were missing in 1.0.0 (for example Ą, Ş, Љ, Җ) were typed
  in Microsoft Word with Bitig 1.0.0, Word may have saved them with explicit formatting in another font
  (such as Calibri). This formatting stays in the document after the update. To fix it: open the document,
  select the text (Ctrl+A or the affected paragraphs), choose the Bitig font again in the font list, and save.
  Documents without such characters and new documents are not affected.
