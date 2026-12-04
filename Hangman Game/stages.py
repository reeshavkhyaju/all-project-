def render_stage(misses):
    stages = [
            [
                "  +---+ ",
                "  |   | ",
                "      | ",
                "      | ",
                "      | ",
                "      | ",
                "=========",
            ],
            [
                "  +---+ ",
                "  |   | ",
                "  O   | ",
                "      | ",
                "      | ",
                "      | ",
                "=========",
            ],
            [
                "  +---+ ",
                "  |   | ",
                "  O   | ",
                "  |   | ",
                "      | ",
                "      | ",
                "=========",
            ],
            [
                "  +---+ ",
                "  |   | ",
                "  O   | ",
                " /|   | ",
                "      | ",
                "      | ",
                "=========",
            ],
            [
                "  +---+ ",
                "  |   | ",
                "  O   | ",
                " /|\\  | ",
                "      | ",
                "      | ",
                "=========",
            ],
            [
                "  +---+ ",
                "  |   | ",
                "  O   | ",
                " /|\\  | ",
                " /    | ",
                "      | ",
                "=========",
            ],
            [
                "  +---+ ",
                "  |   | ",
                "  O   | ",
                " /|\\  | ",
                " / \\  | ",
                "      | ",
                "=========",
            ]
        ]

    stage = stages[0]

    if misses == 1:
        stage = stages[1]  # head
    if misses == 2:
        stage = stages[2]  # torso
    if misses == 3:
        stage = stages[3]  # right arm
    if misses == 4:
        stage = stages[4]  # left arm
    if misses == 5:
        stage = stages[5]  # left leg
    if misses >= 6:
        stage = stages[6]  # right leg

    print()

    for line in stage:
        print(line)
