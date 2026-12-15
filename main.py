import os

ENTRY = """SAME FACE—MARA VOSS,34
FACE LOCK(verbatim,first): long oval face,high cheekbones,straight jaw; almond hazel eyes 1 eye-width apart,straight dark brows low over eyes; narrow straight nose,upturned tip; full lower/thin upper lip,mole left cheek; warm-olive skin,visible pores; center-part black hair to collarbone,temple peaks. Same seed/face-ref.
STYLE+LIGHT: matte 35mm film,muted teal/amber,fine grain,soft contrast; warm 3200K key camera-left 45°,cool teal rim right,open shadows; no flash/neon/pastel/plastic skin.
TEMPLATE:[FACE]+[STYLE+LIGHT]+{scene=rainy cafe}{pose=seated,gaze to lens}{wardrobe=rust coat}{camera=50mm,eye-level,waist-up}. Change only {};lock beats slot. Swap FACE for new face.
3 SCENES,locks fixed:1 rainy cafe,rust coat,with cup 2 dawn rooftop,indigo jacket,wind hair 3 night train,cream sweater,reading.
CHECK(any NO=reject):mole left? eye gap/brows/jaw/hairline same? key left,rim right? teal/amber only? 5 fingers,pores not plastic? Fix:LOCK first,cut scene,rerun."""


def main() -> None:
    """Write the formula; the gate accepts 1..1000 non-blank characters."""
    assert ENTRY.strip() and 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
