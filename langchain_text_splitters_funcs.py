"""مولّد تلقائياً — مكتبة langchain_text_splitters لـ APL.

مكتبة langchain_text_splitters للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_text_splitters، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_TEXT_SPLITTERS_FUNCS = {
    "لانجتشين_نص_سبليتيرس_أساس_توكين_نص_سبليتير": "langchain_text_splitters.base.TokenTextSplitter",
    "لانجتشين_نص_سبليتيرس_أساس_توكين_نص_سبليتير_فروم_تيكتوكين_ينكودير": "langchain_text_splitters.base.TokenTextSplitter.from_tiktoken_encoder",
    "لانجتشين_نص_سبليتيرس_أساس_توكين_نص_سبليتير_قسّم_نص": "langchain_text_splitters.base.TokenTextSplitter.split_text",
    "لانجتشين_نص_سبليتيرس_أساس_توكينيزير": "langchain_text_splitters.base.Tokenizer",
    "لانجتشين_نص_سبليتيرس_أساس_قسّم_نص_عند_توكينس": "langchain_text_splitters.base.split_text_on_tokens",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج": "langchain_text_splitters.base.Language",
    "لانجتشين_نص_سبليتيرس_أساس_نص_سبليتير": "langchain_text_splitters.base.TextSplitter",
    "لانجتشين_نص_سبليتيرس_أساس_نص_سبليتير_إنشاء_دوكومينتس": "langchain_text_splitters.base.TextSplitter.create_documents",
    "لانجتشين_نص_سبليتيرس_أساس_نص_سبليتير_ترانسفورم_دوكومينتس": "langchain_text_splitters.base.TextSplitter.transform_documents",
    "لانجتشين_نص_سبليتيرس_أساس_نص_سبليتير_فروم_تيكتوكين_ينكودير": "langchain_text_splitters.base.TextSplitter.from_tiktoken_encoder",
    "لانجتشين_نص_سبليتيرس_أساس_نص_سبليتير_فروم_هوجينجفاك_توكينيزير": "langchain_text_splitters.base.TextSplitter.from_huggingface_tokenizer",
    "لانجتشين_نص_سبليتيرس_أساس_نص_سبليتير_قسّم_دوكومينتس": "langchain_text_splitters.base.TextSplitter.split_documents",
    "لانجتشين_نص_سبليتيرس_أساس_نص_سبليتير_قسّم_نص": "langchain_text_splitters.base.TextSplitter.split_text",
    "لانجتشين_نص_سبليتيرس_بيثون_بيثون_كود_نص_سبليتير": "langchain_text_splitters.python.PythonCodeTextSplitter",
    "لانجتشين_نص_سبليتيرس_تشاراكتير_تشاراكتير_نص_سبليتير": "langchain_text_splitters.character.CharacterTextSplitter",
    "لانجتشين_نص_سبليتيرس_تشاراكتير_تشاراكتير_نص_سبليتير_قسّم_نص": "langchain_text_splitters.character.CharacterTextSplitter.split_text",
    "لانجتشين_نص_سبليتيرس_تشاراكتير_ريكورسيف_تشاراكتير_نص_سبليتير": "langchain_text_splitters.character.RecursiveCharacterTextSplitter",
    "لانجتشين_نص_سبليتيرس_تشاراكتير_ريكورسيف_تشاراكتير_نص_سبليتير_جلب_سيباراتورس_فور_لانجواج": "langchain_text_splitters.character.RecursiveCharacterTextSplitter.get_separators_for_language",
    "لانجتشين_نص_سبليتيرس_تشاراكتير_ريكورسيف_تشاراكتير_نص_سبليتير_فروم_لانجواج": "langchain_text_splitters.character.RecursiveCharacterTextSplitter.from_language",
    "لانجتشين_نص_سبليتيرس_تشاراكتير_ريكورسيف_تشاراكتير_نص_سبليتير_قسّم_نص": "langchain_text_splitters.character.RecursiveCharacterTextSplitter.split_text",
    "لانجتشين_نص_سبليتيرس_جسكس_JS_فراميورك_نص_سبليتير": "langchain_text_splitters.jsx.JSFrameworkTextSplitter",
    "لانجتشين_نص_سبليتيرس_جسكس_JS_فراميورك_نص_سبليتير_قسّم_نص": "langchain_text_splitters.jsx.JSFrameworkTextSplitter.split_text",
    "لانجتشين_نص_سبليتيرس_جسون_ريكورسيف_جسون_سبليتير": "langchain_text_splitters.json.RecursiveJsonSplitter",
    "لانجتشين_نص_سبليتيرس_جسون_ريكورسيف_جسون_سبليتير_إنشاء_دوكومينتس": "langchain_text_splitters.json.RecursiveJsonSplitter.create_documents",
    "لانجتشين_نص_سبليتيرس_جسون_ريكورسيف_جسون_سبليتير_قسّم_جسون": "langchain_text_splitters.json.RecursiveJsonSplitter.split_json",
    "لانجتشين_نص_سبليتيرس_جسون_ريكورسيف_جسون_سبليتير_قسّم_نص": "langchain_text_splitters.json.RecursiveJsonSplitter.split_text",
    "لانجتشين_نص_سبليتيرس_سباسي_سباسي_نص_سبليتير": "langchain_text_splitters.spacy.SpacyTextSplitter",
    "لانجتشين_نص_سبليتيرس_سباسي_سباسي_نص_سبليتير_قسّم_نص": "langchain_text_splitters.spacy.SpacyTextSplitter.split_text",
    "لانجتشين_نص_سبليتيرس_سينتينك_ترانسفورميرس_سينتينك_ترانسفورميرس_توكين_نص_سبليتير": "langchain_text_splitters.sentence_transformers.SentenceTransformersTokenTextSplitter",
    "لانجتشين_نص_سبليتيرس_سينتينك_ترانسفورميرس_سينتينك_ترانسفورميرس_توكين_نص_سبليتير_عدد_توكينس": "langchain_text_splitters.sentence_transformers.SentenceTransformersTokenTextSplitter.count_tokens",
    "لانجتشين_نص_سبليتيرس_سينتينك_ترانسفورميرس_سينتينك_ترانسفورميرس_توكين_نص_سبليتير_قسّم_نص": "langchain_text_splitters.sentence_transformers.SentenceTransformersTokenTextSplitter.split_text",
    "لانجتشين_نص_سبليتيرس_كونلبي_كونلبي_نص_سبليتير": "langchain_text_splitters.konlpy.KonlpyTextSplitter",
    "لانجتشين_نص_سبليتيرس_كونلبي_كونلبي_نص_سبليتير_قسّم_نص": "langchain_text_splitters.konlpy.KonlpyTextSplitter.split_text",
    "لانجتشين_نص_سبليتيرس_لاتيكس_لاتيكس_نص_سبليتير": "langchain_text_splitters.latex.LatexTextSplitter",
    "لانجتشين_نص_سبليتيرس_ماركدون_سطر_نوع": "langchain_text_splitters.markdown.LineType",
    "لانجتشين_نص_سبليتيرس_ماركدون_ماركدون_نص_سبليتير": "langchain_text_splitters.markdown.MarkdownTextSplitter",
    "لانجتشين_نص_سبليتيرس_ماركدون_ماركدون_هيدير_نص_سبليتير": "langchain_text_splitters.markdown.MarkdownHeaderTextSplitter",
    "لانجتشين_نص_سبليتيرس_ماركدون_ماركدون_هيدير_نص_سبليتير_اجريجات_أسطر_إلى_تشونكس": "langchain_text_splitters.markdown.MarkdownHeaderTextSplitter.aggregate_lines_to_chunks",
    "لانجتشين_نص_سبليتيرس_ماركدون_ماركدون_هيدير_نص_سبليتير_قسّم_نص": "langchain_text_splitters.markdown.MarkdownHeaderTextSplitter.split_text",
    "لانجتشين_نص_سبليتيرس_ماركدون_هيدير_نوع": "langchain_text_splitters.markdown.HeaderType",
    "لانجتشين_نص_سبليتيرس_ماركدون_يكسبيريمينتال_ماركدون_سينتاكس_نص_سبليتير": "langchain_text_splitters.markdown.ExperimentalMarkdownSyntaxTextSplitter",
    "لانجتشين_نص_سبليتيرس_ماركدون_يكسبيريمينتال_ماركدون_سينتاكس_نص_سبليتير_قسّم_نص": "langchain_text_splitters.markdown.ExperimentalMarkdownSyntaxTextSplitter.split_text",
    "لانجتشين_نص_سبليتيرس_نلتك_NLTK_نص_سبليتير": "langchain_text_splitters.nltk.NLTKTextSplitter",
    "لانجتشين_نص_سبليتيرس_نلتك_NLTK_نص_سبليتير_قسّم_نص": "langchain_text_splitters.nltk.NLTKTextSplitter.split_text",
    "لانجتشين_نص_سبليتيرس_هتمل_HTML_سيكتيون_سبليتير": "langchain_text_splitters.html.HTMLSectionSplitter",
    "لانجتشين_نص_سبليتيرس_هتمل_HTML_سيكتيون_سبليتير_إنشاء_دوكومينتس": "langchain_text_splitters.html.HTMLSectionSplitter.create_documents",
    "لانجتشين_نص_سبليتيرس_هتمل_HTML_سيكتيون_سبليتير_قسّم_دوكومينتس": "langchain_text_splitters.html.HTMLSectionSplitter.split_documents",
    "لانجتشين_نص_سبليتيرس_هتمل_HTML_سيكتيون_سبليتير_قسّم_نص": "langchain_text_splitters.html.HTMLSectionSplitter.split_text",
    "لانجتشين_نص_سبليتيرس_هتمل_HTML_سيكتيون_سبليتير_قسّم_نص_فروم_ملف": "langchain_text_splitters.html.HTMLSectionSplitter.split_text_from_file",
    "لانجتشين_نص_سبليتيرس_هتمل_HTML_سيكتيون_سبليتير_قسّم_هتمل_حسب_هيديرس": "langchain_text_splitters.html.HTMLSectionSplitter.split_html_by_headers",
    "لانجتشين_نص_سبليتيرس_هتمل_HTML_سيكتيون_سبليتير_كونفيرت_بوسيبل_تاجس_إلى_هيدير": "langchain_text_splitters.html.HTMLSectionSplitter.convert_possible_tags_to_header",
    "لانجتشين_نص_سبليتيرس_هتمل_HTML_سيمانتيك_بريسيرفينج_سبليتير": "langchain_text_splitters.html.HTMLSemanticPreservingSplitter",
    "لانجتشين_نص_سبليتيرس_هتمل_HTML_سيمانتيك_بريسيرفينج_سبليتير_ترانسفورم_دوكومينتس": "langchain_text_splitters.html.HTMLSemanticPreservingSplitter.transform_documents",
    "لانجتشين_نص_سبليتيرس_هتمل_HTML_سيمانتيك_بريسيرفينج_سبليتير_قسّم_نص": "langchain_text_splitters.html.HTMLSemanticPreservingSplitter.split_text",
    "لانجتشين_نص_سبليتيرس_هتمل_HTML_هيدير_نص_سبليتير": "langchain_text_splitters.html.HTMLHeaderTextSplitter",
    "لانجتشين_نص_سبليتيرس_هتمل_HTML_هيدير_نص_سبليتير_قسّم_نص": "langchain_text_splitters.html.HTMLHeaderTextSplitter.split_text",
    "لانجتشين_نص_سبليتيرس_هتمل_HTML_هيدير_نص_سبليتير_قسّم_نص_فروم_ملف": "langchain_text_splitters.html.HTMLHeaderTextSplitter.split_text_from_file",
    "لانجتشين_نص_سبليتيرس_هتمل_HTML_هيدير_نص_سبليتير_قسّم_نص_فروم_ورل": "langchain_text_splitters.html.HTMLHeaderTextSplitter.split_text_from_url",
    "لانجتشين_نص_سبليتيرس_هتمل_يليمينت_نوع": "langchain_text_splitters.html.ElementType",
}

LANGCHAIN_TEXT_SPLITTERS_CONSTS = {
    "لانجتشين_نص_سبليتيرس_TYPE_تشيكينج": "langchain_text_splitters.TYPE_CHECKING",
    "لانجتشين_نص_سبليتيرس_أساس_TYPE_تشيكينج": "langchain_text_splitters.base.TYPE_CHECKING",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_C": "langchain_text_splitters.base.Language.C",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_COBOL": "langchain_text_splitters.base.Language.COBOL",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_CPP": "langchain_text_splitters.base.Language.CPP",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_GO": "langchain_text_splitters.base.Language.GO",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_HTML": "langchain_text_splitters.base.Language.HTML",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_JAVA": "langchain_text_splitters.base.Language.JAVA",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_JS": "langchain_text_splitters.base.Language.JS",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_LATEX": "langchain_text_splitters.base.Language.LATEX",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_LUA": "langchain_text_splitters.base.Language.LUA",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_PERL": "langchain_text_splitters.base.Language.PERL",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_PHP": "langchain_text_splitters.base.Language.PHP",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_PROTO": "langchain_text_splitters.base.Language.PROTO",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_R": "langchain_text_splitters.base.Language.R",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_RST": "langchain_text_splitters.base.Language.RST",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_RUBY": "langchain_text_splitters.base.Language.RUBY",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_RUST": "langchain_text_splitters.base.Language.RUST",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_SCALA": "langchain_text_splitters.base.Language.SCALA",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_SOL": "langchain_text_splitters.base.Language.SOL",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_SWIFT": "langchain_text_splitters.base.Language.SWIFT",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_TS": "langchain_text_splitters.base.Language.TS",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_بويرشيل": "langchain_text_splitters.base.Language.POWERSHELL",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_بيثون": "langchain_text_splitters.base.Language.PYTHON",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_فيسوالباسيك6": "langchain_text_splitters.base.Language.VISUALBASIC6",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_كشارب": "langchain_text_splitters.base.Language.CSHARP",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_كوتلين": "langchain_text_splitters.base.Language.KOTLIN",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_ماركدون": "langchain_text_splitters.base.Language.MARKDOWN",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_هاسكيل": "langchain_text_splitters.base.Language.HASKELL",
    "لانجتشين_نص_سبليتيرس_أساس_لانجواج_يليكسير": "langchain_text_splitters.base.Language.ELIXIR",
    "لانجتشين_نص_سبليتيرس_سباسي_TYPE_تشيكينج": "langchain_text_splitters.spacy.TYPE_CHECKING",
    "لانجتشين_نص_سبليتيرس_نلتك_TYPE_تشيكينج": "langchain_text_splitters.nltk.TYPE_CHECKING",
    "لانجتشين_نص_سبليتيرس_هتمل_TYPE_تشيكينج": "langchain_text_splitters.html.TYPE_CHECKING",
}

IMPORT_MODULES = ['langchain_text_splitters', 'langchain_text_splitters.base', 'langchain_text_splitters.character', 'langchain_text_splitters.html', 'langchain_text_splitters.json', 'langchain_text_splitters.jsx', 'langchain_text_splitters.konlpy', 'langchain_text_splitters.latex', 'langchain_text_splitters.markdown', 'langchain_text_splitters.nltk', 'langchain_text_splitters.python', 'langchain_text_splitters.sentence_transformers', 'langchain_text_splitters.spacy']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_text_splitters)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_TEXT_SPLITTERS_HELP = [
    "# langchain_text_splitters - مكتبة langchain_text_splitters للغة APL",
]

_LANGCHAIN_TEXT_SPLITTERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_text_splitters_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_TEXT_SPLITTERS_CONSTS:
        return LANGCHAIN_TEXT_SPLITTERS_CONSTS[word]
    if word in LANGCHAIN_TEXT_SPLITTERS_FUNCS:
        return LANGCHAIN_TEXT_SPLITTERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_TEXT_SPLITTERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_TEXT_SPLITTERS_TOKEN.sub(_langchain_text_splitters_replace, text)
