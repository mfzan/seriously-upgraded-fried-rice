#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice — make.fun entry.

Writes the complete recipe text to /output/entry.txt.
Only the file is chmodded (0644); the /output directory itself is never touched.
"""

import os

RECIPE = """THE SERIOUSLY UPGRADED FRIED RICE
Wok-Edge Soy Caramelization with Lap Cheong & Shrimp

Serves 2 generously. Active cooking: 15 minutes. The rice must be cooked the day before.

WHY THIS IS AN UPGRADE
Most home fried rice fails in the same three ways: soft grains that clump, sauce dumped straight onto the rice so it steams instead of fries, and one flat salty note. This recipe fixes all three. Day-old jasmine rice goes into a screaming-hot wok, the protein is a sweet-savoury pair - lap cheong (Chinese sausage) and shrimp - and the soy sauce never touches the rice directly: it is drizzled around the bare, blazing edge of the wok, where it boils, darkens and caramelizes in seconds before it is folded through. The result is smoky, glossy, separate grains with a faint char at the edges - restaurant fried rice, from a home stove.

INGREDIENTS

The rice
- 3 cups (450 g) cooked jasmine rice, cooked the day before, chilled uncovered in the fridge overnight

The sauce (stir together in a small bowl)
- 1 tablespoon light soy sauce
- 1 teaspoon dark soy sauce
- 1 tablespoon oyster sauce
- 1 teaspoon Shaoxing wine
- 1 teaspoon toasted sesame oil
- 1/2 teaspoon sugar
- 1/4 teaspoon ground white pepper

The protein
- 2 lap cheong (Chinese sausage), about 60 g total, sliced into thin coins
- 150 g raw shrimp, peeled and deveined, patted very dry
- 2 large eggs, beaten with a pinch of salt

The vegetables
- 1 medium carrot (about 80 g), finely diced
- 100 g frozen peas, thawed and drained
- 2 spring onions, whites and greens sliced separately

The aromatics
- 4 garlic cloves (about 1 tablespoon), finely minced
- 1 tablespoon fresh ginger, finely grated
- 2 tablespoons neutral oil with a high smoke point (peanut or rice bran oil)
- 1 teaspoon chilli crisp, to serve (optional)

METHOD

1. Prep everything first (5 minutes). Break the cold rice apart with wet hands until no clumps remain. Set the sauce bowl, proteins, vegetables and aromatics in small bowls beside the stove - once the wok is hot, there is no time to chop.

2. Scramble the eggs (1 minute, high heat). Heat 1 teaspoon of the oil in a wok over high heat until it shimmers. Pour in the eggs, let them set for 10 seconds, then push and fold with a spatula for 30 seconds until just-set ribbons form. Tip onto a plate - slightly underdone is right, they finish in the rice.

3. Render the lap cheong (2 minutes, medium-high heat). Add the sausage coins to the dry wok. Cook 2 minutes, stirring, until the edges curl and the fat renders out and glistens. The sausage's own fat is the first layer of flavour - do not add oil yet.

4. Sear the shrimp (2 minutes, high heat). Push the sausage to one side, add the remaining oil, and lay the shrimp in a single layer. Sear 60-90 seconds without moving, until pink underneath, then flip and cook 30 seconds more. Remove to the plate with the eggs the moment they curl into a C - a tight O means overcooked.

5. Bloom the aromatics (30 seconds, high heat). Add the garlic, ginger and spring onion whites to the wok. Stir constantly for 30 seconds until fragrant - the garlic should smell nutty, never brown.

6. Fry the rice (3 minutes, highest heat). Add the carrot and the cold rice. Press the rice flat against the wok with the spatula, leave it 20 seconds to catch a little char, then fold and repeat for 2-3 minutes. You want to hear a constant sizzle; if it goes quiet, the wok is too cool - wait, don't stir.

7. The wok-edge soy caramelization (45 seconds, highest heat). Push the rice to one side so a crescent of bare wok shows. Pour the sauce in a thin stream around that bare, blazing edge - not onto the rice. It will hiss, bubble and darken in 15-20 seconds. As soon as it thickens and smells smoky-sweet, toss the rice through it. This is the whole upgrade: sauce caramelized on hot steel, not steamed into soft grains.

8. Finish (1 minute, high heat). Fold in the eggs, sausage, shrimp, peas and spring onion greens. Toss for 1 minute until everything is hot and glossy. Taste - it should be savoury, faintly sweet, smoky. Serve at once, with chilli crisp on the side.

TWO VARIATIONS

1. Smoky Bacon & Kimchi. Swap the lap cheong for 80 g smoked streaky bacon, diced, and the shrimp for 100 g chopped kimchi (squeezed dry). Render the bacon the same way, add the kimchi with the aromatics, and cut the light soy sauce to 2 teaspoons - the kimchi brings its own salt and tang.

2. Green Garden Tofu (vegetarian). Swap both proteins for 200 g firm tofu, pressed and cut into 1 cm cubes, fried in 1 tablespoon oil over high heat for 3 minutes until golden, and 100 g edamame instead of peas. Add 1 teaspoon of white miso to the sauce bowl for the savoury depth the sausage would have given.

THREE TIPS: THE NEVER-SOGGY TRIO

1. Cold, dry, day-old rice. Fresh rice is too wet and steams into mush. Cook jasmine rice the day before, spread it on a tray to cool, then chill it uncovered overnight - the fridge dries the surface of every grain so they fry separately.

2. A wok hotter than you think, and never crowd it. The wok must be smoking before the rice goes in, and the rice must fit in one layer. If you double the recipe, cook it in two batches - a crowded wok drops the temperature and the rice boils in its own steam.

3. Sauce around the edge, never on top. Pouring sauce onto the rice soaks the grains before the heat can fry them. Drizzled onto bare hot steel, the sauce reduces and caramelizes in seconds, coating the grains in flavour instead of water.
"""


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # Only the file is chmodded (0644). Never chmod the /output directory.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
