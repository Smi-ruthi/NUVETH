"""NUVETH: five curated, microscale chemistry practical notes.

The procedures below are concise educational summaries based on the cited
school/university laboratory manuals. They are not permission to work alone:
use only the quantities and reagents approved by the institution's manual and
perform practical work under an instructor's supervision.
"""
import re

EXPERIMENTS = [
    {
        "id": "glucose_benedict", "name": "Glucose", "formula": "C₆H₁₂O₆",
        "test": "Benedict’s test for reducing sugar", "group": "Carbohydrate",
        "aliases": ["glucose", "dextrose", "benedict", "benedict's test", "reducing sugar", "reducing sugars"],
        "aim": "To check whether the sample contains a reducing sugar such as glucose.",
        "principle": "Glucose reduces copper(II) ions in alkaline Benedict’s reagent on heating, producing copper(I) oxide. The colour may change from blue through green, yellow or orange to a brick-red precipitate depending on the amount of reducing sugar.",
        "components": [
            ["Glucose sample solution", "2–3 drops"],
            ["Benedict’s reagent", "1 mL"],
            ["Distilled water", "As needed for the water bath"],
            ["Apparatus", "Micro test tube, dropper, test-tube holder and hot-water bath"],
        ],
        "steps": [
            "Label a clean micro test tube and place it in a test-tube rack.",
            "Measure 1 mL of Benedict’s reagent into the tube.",
            "Add 2–3 drops of the glucose sample solution and mix gently.",
            "Warm the tube in a hot-water bath as directed by the laboratory manual; do not heat it directly over a flame.",
            "Remove the tube with a holder and record the final colour and any precipitate.",
        ],
        "speech_steps": [
            "Put one millilitre of Benedict’s reagent into a clean test tube.",
            "Add two to three drops of the glucose solution and mix gently.",
            "Warm the tube in a hot-water bath. Do not use a direct flame.",
            "Remove it with a holder and note the colour or precipitate.",
        ],
        "observation": "A positive result may show a change from blue to green, yellow, orange or a brick-red precipitate. The exact shade depends on concentration.",
        "inference": "A positive result indicates a reducing sugar; Benedict’s test alone does not prove that the sample is glucose specifically.",
        "equation": "Reducing sugar + Cu²⁺ (alkaline, heat) → oxidised sugar + Cu₂O(s) ↓ (simplified)",
        "precautions": [
            "Use a hot-water bath and a test-tube holder; never point the tube towards anyone.",
            "Do not taste the sample or reagent.",
            "Use clean droppers and dispose of copper-containing waste as instructed.",
        ],
        "source_note": "Quantity basis: NCERT Microscale Chemistry Laboratory Kit, Benedict’s test (1 mL reagent + 2–3 drops sample).",
    },
    {
        "id": "starch_iodine", "name": "Starch", "formula": "(C₆H₁₀O₅)ₙ",
        "test": "Iodine test for starch", "group": "Carbohydrate / polysaccharide",
        "aliases": ["starch", "iodine test", "iodine test for starch", "amylose", "amylopectin"],
        "aim": "To identify starch in a prepared sample or suspension.",
        "principle": "Iodine forms a coloured inclusion complex with the helical amylose component of starch, producing a characteristic blue or blue-black colour.",
        "components": [
            ["Starch", "0.5 g for preparing the reference starch solution"],
            ["Water", "5 mL to make a slurry, then 50 mL boiling water"],
            ["Iodine solution", "A few drops"],
            ["Apparatus", "Beaker, test tube, glass rod and dropper"],
        ],
        "steps": [
            "Make a smooth slurry by mixing 0.5 g starch with 5 mL water.",
            "Pour the slurry into 50 mL boiling water while stirring to prepare an aqueous starch colloid; allow it to cool before testing.",
            "Transfer a small portion of the cooled starch solution into a clean test tube.",
            "Add a few drops of iodine solution and mix gently.",
            "Record whether a blue or blue-black colour appears.",
        ],
        "speech_steps": [
            "Mix half a gram of starch with five millilitres of water to make a smooth slurry.",
            "With instructor supervision, stir it into fifty millilitres of boiling water, then allow it to cool.",
            "Transfer a small amount into a clean test tube.",
            "Add a few drops of iodine solution and mix gently.",
            "Look for a blue or blue-black colour.",
        ],
        "observation": "A blue or blue-black colour indicates a positive starch–iodine reaction. The colour may disappear on warming and return on cooling.",
        "inference": "The blue or blue-black colour supports the presence of starch; iodine is not a general test for all carbohydrates.",
        "equation": "Starch + iodine ⇌ starch–iodine inclusion complex (not a simple stoichiometric equation)",
        "precautions": [
            "Prepare the hot starch solution only with instructor supervision; handle boiling water carefully.",
            "Use a small quantity of iodine and avoid skin or clothing contact.",
            "Do not ingest the sample or reagent.",
        ],
        "source_note": "Quantity basis: NCERT Class XII Chemistry Laboratory Manual, starch iodine test (0.5 g starch + 5 mL water, added to 50 mL boiling water; a few drops iodine).",
    },
    {
        "id": "nacl_chloride", "name": "Sodium chloride", "formula": "NaCl",
        "test": "Silver nitrate test for chloride ion", "group": "Inorganic salt",
        "aliases": ["sodium chloride", "nacl", "common salt", "chloride", "chloride ion", "silver nitrate test"],
        "aim": "To check for chloride ions in an aqueous salt solution.",
        "principle": "Silver ions react with chloride ions to form a white curdy precipitate of silver chloride. The precipitate dissolves in aqueous ammonia under the specified confirmatory conditions.",
        "components": [
            ["Aqueous salt sample", "4 drops"],
            ["Dilute nitric acid", "Add dropwise to acidify; exact drop count depends on the sample"],
            ["Silver nitrate solution", "4 drops"],
            ["Aqueous ammonium hydroxide", "6–7 drops for the solubility check"],
            ["Apparatus", "Micro test tube, rack and separate droppers"],
        ],
        "steps": [
            "Place 4 drops of the aqueous salt solution in a clean micro test tube.",
            "Acidify with dilute nitric acid as directed by the practical manual.",
            "Add 4 drops of silver nitrate solution and mix gently.",
            "Observe the precipitate; a white curdy precipitate is consistent with chloride.",
            "For the manual’s confirmatory solubility check, add 6–7 drops of aqueous ammonium hydroxide and shake gently; record whether the white precipitate dissolves.",
        ],
        "speech_steps": [
            "Place four drops of the salt solution in a clean micro test tube.",
            "Acidify it with dilute nitric acid, following your practical manual.",
            "Add four drops of silver nitrate and mix gently.",
            "Look for a white curdy precipitate.",
            "For the confirmatory check, add six to seven drops of ammonium hydroxide and observe whether the precipitate dissolves.",
        ],
        "observation": "A white curdy precipitate forms. In the prescribed ammonia check, silver chloride dissolves.",
        "inference": "The result supports the presence of chloride ions. It does not establish sodium ions; use the prescribed cation test separately before identifying the whole salt as sodium chloride.",
        "equation": "Ag⁺(aq) + Cl⁻(aq) → AgCl(s) ↓",
        "precautions": [
            "Use dilute nitric acid only; never substitute concentrated acid.",
            "Silver nitrate can stain and irritate; avoid skin and eye contact.",
            "Collect silver-containing mixtures in the designated waste container; do not pour them into the sink.",
        ],
        "source_note": "Quantity basis: NCERT Microscale Chemistry Laboratory Kit, halide test (4 drops sample, 4 drops AgNO₃, then 6–7 drops NH₄OH). Acidification is specified but the manual does not prescribe a fixed acid drop count.",
    },
    {
        "id": "fecl3_ferric", "name": "Ferric chloride", "formula": "FeCl₃",
        "test": "Potassium thiocyanate test for Fe³⁺", "group": "Inorganic salt",
        "aliases": ["ferric chloride", "fecl3", "ferric", "iron iii", "iron(iii)", "ferric ion", "thiocyanate test"],
        "aim": "To confirm ferric ions, Fe³⁺, in a fresh aqueous test solution.",
        "principle": "Fe³⁺ ions react with thiocyanate ions to form a blood-red iron(III) thiocyanate complex.",
        "components": [
            ["Fresh Fe³⁺ test solution", "5 drops"],
            ["0.1 M potassium thiocyanate (KSCN)", "2 drops"],
            ["Apparatus", "Clean test tube, rack and dropper"],
        ],
        "steps": [
            "Place 5 drops of fresh Fe³⁺ test solution in a clean test tube.",
            "Add 2 drops of 0.1 M potassium thiocyanate solution.",
            "Mix gently and observe the solution colour.",
            "Record the appearance of a blood-red colour if the test is positive.",
        ],
        "speech_steps": [
            "Put five drops of fresh ferric-ion solution into a clean test tube.",
            "Add two drops of zero-point-one molar potassium thiocyanate.",
            "Mix gently and look for a blood-red colour.",
        ],
        "observation": "A blood-red solution or colouration is produced when Fe³⁺ is present.",
        "inference": "The blood-red complex supports the presence of Fe³⁺. Do not identify ferric chloride from solution colour alone; test chloride separately if required.",
        "equation": "Fe³⁺(aq) + SCN⁻(aq) ⇌ [FeSCN]²⁺(aq) (simplified)",
        "precautions": [
            "Use freshly prepared test solution and the stated dilute reagent concentration.",
            "Avoid contact with reagents; wear goggles, coat and gloves as prescribed.",
            "Do not mix the test mixture with other reagents; dispose of it as instructed.",
        ],
        "source_note": "Quantity basis: University of the Philippines Diliman, General Chemistry I Laboratory Manual (5 drops Fe³⁺ solution + 2 drops 0.1 M KSCN).",
    },
    {
        "id": "cuso4_copper", "name": "Copper(II) sulphate", "formula": "CuSO₄",
        "test": "Aqueous ammonia test for Cu²⁺", "group": "Inorganic salt",
        "aliases": ["copper sulphate", "copper sulfate", "cuso4", "cupric sulphate", "copper(ii) sulphate", "copper ion", "cu2+", "ammonia test"],
        "aim": "To identify copper(II) ions in a fresh aqueous sample.",
        "principle": "A small amount of aqueous ammonia initially produces a pale-blue copper(II) hydroxide precipitate. In excess ammonia, the precipitate dissolves and a deep-blue tetraamminecopper(II) complex forms.",
        "components": [
            ["Fresh Cu²⁺ sample solution", "5 drops"],
            ["Aqueous ammonia (NH₃)", "Add dropwise until the initial precipitate forms, then add a small excess as directed"],
            ["Apparatus", "Clean test tube, rack, dropper and test-tube holder"],
        ],
        "steps": [
            "Place 5 drops of fresh Cu²⁺ sample solution in a clean test tube.",
            "Add aqueous ammonia drop by drop, mixing gently, until a pale-blue precipitate first appears.",
            "Continue adding ammonia carefully in excess, following the instructor’s specified concentration and endpoint.",
            "Observe whether the pale-blue precipitate dissolves to form a deep-blue solution.",
            "Record both the initial precipitate and the final solution colour.",
        ],
        "speech_steps": [
            "Place five drops of the copper-ion sample in a clean test tube.",
            "Add aqueous ammonia drop by drop until a pale-blue precipitate appears.",
            "Then add ammonia in excess, only as directed by your instructor.",
            "A deep-blue solution indicates the copper-ammonia complex.",
        ],
        "observation": "A pale-blue precipitate appears initially. In excess ammonia, it dissolves to give a deep-blue solution.",
        "inference": "The deep-blue ammine complex supports the presence of Cu²⁺ ions.",
        "equation": "Cu²⁺ + 4NH₃ ⇌ [Cu(NH₃)₄]²⁺ (deep-blue complex; simplified)",
        "precautions": [
            "Ammonia vapour is irritating; work in a well-ventilated area or fume hood as instructed.",
            "Use only the concentration and amount approved by the laboratory instructor; do not inhale fumes directly.",
            "Collect copper-containing waste in the designated inorganic waste container.",
        ],
        "source_note": "Quantity basis: University of the Philippines Diliman, General Chemistry I Laboratory Manual: 5 drops of cation solution; add 1.0 M NH₃ dropwise and then excess. Exact excess varies with the sample and must follow the instructor’s endpoint.",
    },
]

# Backwards-compatible names for the existing Flask template.
TOPICS = EXPERIMENTS
REACTIONS = EXPERIMENTS


def _normalise(text):
    return re.sub(r"[^a-z0-9+]+", " ", str(text).lower()).strip()


def find_topic(question):
    q = _normalise(question)
    scored = []
    for experiment in EXPERIMENTS:
        terms = [experiment["name"].lower(), experiment["formula"].lower(), experiment["test"].lower()] + experiment["aliases"]
        for term in terms:
            t = _normalise(term)
            if t and re.search(r"(?<![a-z0-9])" + re.escape(t) + r"(?![a-z0-9])", q):
                scored.append((len(t), experiment))
    if not scored:
        return None
    scored.sort(key=lambda item: item[0], reverse=True)
    return scored[0][1]


def answer_question(question):
    experiment = find_topic(question)
    if experiment is None:
        return {
            "matched": False,
            "title": "Choose one of the five practical tests",
            "aim": "NUVETH currently contains five detailed, checked starter tests.",
            "test": "",
            "principle": "",
            "components": [], "steps": [], "speech_steps": [], "observation": "",
            "inference": "",
            "equation": "",
            "precautions": ["Do not perform an unverified reaction or mix unknown chemicals."],
            "source_note": "Ask about glucose, starch, sodium chloride, ferric chloride or copper(II) sulphate.",
        }
    return {
        "matched": True,
        "title": f"{experiment['name']} ({experiment['formula']})",
        "test": experiment["test"],
        "aim": experiment["aim"],
        "principle": experiment["principle"],
        "components": experiment["components"],
        "steps": experiment["steps"],
        "speech_steps": experiment["speech_steps"],
        "observation": experiment["observation"],
        "inference": experiment["inference"],
        "equation": experiment["equation"],
        "precautions": experiment["precautions"],
        "source_note": experiment["source_note"] + " Educational notes only. Follow your own institution’s practical manual and instructor’s directions.",
    }
