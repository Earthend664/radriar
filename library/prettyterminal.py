import platform, sys
# Format Codes
BOLD = '\033[1m'
ITALIC = '\033[3m'
UNDERLINE = '\033[4m'
FLASHING = '\033[5m'
STRIKETHROUGH = '\033[9m'

# Color escape codes
BLACK = '\033[30m'
RED = '\033[31m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
BLUE = '\033[34m'
MAGENTA = '\033[35m'
PURPLE = '\033[;35m'
CYAN = '\033[36m'
# Strong colour escape codes
S_RED = '\033[91m'
S_GREEN = '\033[92m'
S_YELLOW = '\033[93m'
S_BLUE = '\033[94m'
S_MAGENTA = '\033[95m'
S_CYAN = '\033[96m'

# Background colour escape codes
WHITE_BACKGROUND = '\033[7m'
RED_BACKGROUND = '\033[41m'
GREEN_BACKGROUND = '\033[42m'
YELLOW_BACKGROUND = '\033[43m'
BLUE_BACKGROUND = '\033[44m'
PURPLE_BACKGROUND = '\033[45m'
CYAN_BACKGROUND = '\033[46m'
GREY_BACKGROUND = '\033[47m'
# Strong background colour escape codes
S_RED_BACKGROUND = '\033[101m'
S_GREEN_BACKGROUND = '\033[102m'
S_YELLOW_BACKGROUND = '\033[103m'
S_BLUE_BACKGROUND = '\033[104m'
S_PURPLE_BACKGROUND = '\033[105m'
S_CYAN_BACKGROUND = '\033[106m'
S_WHITE_BACKGROUND = '\033[107m'

# Clears all styles
RESET = '\033[0m'  # Clear all styles

# Characters
BOX_DRAWING = ["═", "║", "╔", "╗", "╚", "╝", "╠", "╢", "╣", "╦", "╩", "╬"]
TODO = "☐"
CROSSED = "☒"
ARROW = "→"
HEARTS = f"{RED}♥{RESET}"
DIAMONDS = f"{RED}♢{RESET}"
SPADES = f"♠"
CLUBS = f"♧"
SMILEFACE = "😊"
SADFACE = "🙁"
TURTLE = f"{GREEN}🐢{RESET}"
# Windows for some reason has the UTF Checked box reversed. So we need to check which os we are using to use the right character.
os_type = platform.system()
if os_type == "Windows":
    TICKED = "🗹"
else:
    TICKED = "☑"

def _trueLength(line):
    colours = (GREEN, PURPLE, BLUE, RED, YELLOW, MAGENTA, RESET, BOLD)
    for colour in colours:
        if colour in line:
            line = line.replace(colour, "")
    if '🐢' in line:
        turtle = True
        return len(line) + 1
    return len(line)

def clearLine():
    sys.stdout.write('\033[1A')
    sys.stdout.write('\033[2K')
    sys.stdout.flush()

def printTitle(line, colour=GREEN):
    raw = line.strip()
    line_length = _trueLength(raw)
    top_border = colour + "╔" + ("═" * (line_length + 2)) + "╗"
    heading = f"║ {RESET}{raw}{colour} ║"
    bot_border = "╚" + ("═" * (line_length + 2)) + "╝" + RESET
    print(top_border)
    print(heading)
    print(bot_border)

def printHeading(line, colour=BLUE, bold=True):
    line = line.strip()
    line_length = _trueLength(line)
    top_border = colour + "┏" + ("━" * (line_length + 2)) + "┓"
    heading = f"┃ {RESET}{BOLD if bold else None}{line}{RESET}{colour} ┃"
    bot_border = "┗" + ("━" * (line_length + 2)) + "┛" + RESET
    print(top_border)
    print(heading)
    print(bot_border)

def debugPrint(string):
    print(f"[{YELLOW}+{RESET}]{RESET} {string}")

def successPrint(string, alt=False):
    if alt:
        print(f"{BOLD}[{GREEN}+{RESET}{BOLD}]{RESET} {string}")
    else:
        print(f"{GREEN}{BOLD}[+]{RESET} {string}")

def infoPrint(string, indent=0, colour=BLUE, bold=False, alt=False):
    print(f"{"  "*indent}{BOLD if bold else ""}{"" if alt else colour}[{colour if alt else ""}+{RESET if alt else ""}{BOLD if bold else ""}]{RESET} {string}")
