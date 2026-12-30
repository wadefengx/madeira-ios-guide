"""Language selection shared by the two command-line entry points."""

_language = "zh"


def parse_args(parser):
    global _language
    parser.add_argument("--lang", choices=("zh", "en"), default="zh",
                        help="Output language (default: zh). Use --lang en for English.")
    args = parser.parse_args()
    _language = args.lang
    return args


def tr(zh, en):
    return en if _language == "en" else zh
