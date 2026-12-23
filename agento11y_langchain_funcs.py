"""مولّد تلقائياً — مكتبة agento11y_langchain لـ APL.

مكتبة agento11y_langchain للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية agento11y_langchain، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AGENTO11Y_LANGCHAIN_FUNCS = {
    "مكتبة_إنشاء_اجينتو_11_ي_لانجتشين_هاندلير": "agento11y_langchain.create_agento11y_langchain_handler",
    "مكتبة_هاندلير_اجينتو_11_ي_اسينك_لانج_سلسلة_هاندلير": "agento11y_langchain.handler.Agento11yAsyncLangChainHandler",
    "مكتبة_هاندلير_اجينتو_11_ي_اسينك_لانج_سلسلة_هاندلير_عند_تشات_موديل_بدء": "agento11y_langchain.handler.Agento11yAsyncLangChainHandler.on_chat_model_start",
    "مكتبة_هاندلير_اجينتو_11_ي_اسينك_لانج_سلسلة_هاندلير_عند_تول_بدء": "agento11y_langchain.handler.Agento11yAsyncLangChainHandler.on_tool_start",
    "مكتبة_هاندلير_اجينتو_11_ي_اسينك_لانج_سلسلة_هاندلير_عند_تول_خطأ": "agento11y_langchain.handler.Agento11yAsyncLangChainHandler.on_tool_error",
    "مكتبة_هاندلير_اجينتو_11_ي_اسينك_لانج_سلسلة_هاندلير_عند_تول_نهاية": "agento11y_langchain.handler.Agento11yAsyncLangChainHandler.on_tool_end",
    "مكتبة_هاندلير_اجينتو_11_ي_اسينك_لانج_سلسلة_هاندلير_عند_ريتريفير_بدء": "agento11y_langchain.handler.Agento11yAsyncLangChainHandler.on_retriever_start",
    "مكتبة_هاندلير_اجينتو_11_ي_اسينك_لانج_سلسلة_هاندلير_عند_ريتريفير_خطأ": "agento11y_langchain.handler.Agento11yAsyncLangChainHandler.on_retriever_error",
    "مكتبة_هاندلير_اجينتو_11_ي_اسينك_لانج_سلسلة_هاندلير_عند_ريتريفير_نهاية": "agento11y_langchain.handler.Agento11yAsyncLangChainHandler.on_retriever_end",
    "مكتبة_هاندلير_اجينتو_11_ي_اسينك_لانج_سلسلة_هاندلير_عند_سلسلة_بدء": "agento11y_langchain.handler.Agento11yAsyncLangChainHandler.on_chain_start",
    "مكتبة_هاندلير_اجينتو_11_ي_اسينك_لانج_سلسلة_هاندلير_عند_سلسلة_خطأ": "agento11y_langchain.handler.Agento11yAsyncLangChainHandler.on_chain_error",
    "مكتبة_هاندلير_اجينتو_11_ي_اسينك_لانج_سلسلة_هاندلير_عند_سلسلة_نهاية": "agento11y_langchain.handler.Agento11yAsyncLangChainHandler.on_chain_end",
    "مكتبة_هاندلير_اجينتو_11_ي_اسينك_لانج_سلسلة_هاندلير_عند_لم_بدء": "agento11y_langchain.handler.Agento11yAsyncLangChainHandler.on_llm_start",
    "مكتبة_هاندلير_اجينتو_11_ي_اسينك_لانج_سلسلة_هاندلير_عند_لم_جديد_توكين": "agento11y_langchain.handler.Agento11yAsyncLangChainHandler.on_llm_new_token",
    "مكتبة_هاندلير_اجينتو_11_ي_اسينك_لانج_سلسلة_هاندلير_عند_لم_خطأ": "agento11y_langchain.handler.Agento11yAsyncLangChainHandler.on_llm_error",
    "مكتبة_هاندلير_اجينتو_11_ي_اسينك_لانج_سلسلة_هاندلير_عند_لم_نهاية": "agento11y_langchain.handler.Agento11yAsyncLangChainHandler.on_llm_end",
    "مكتبة_هاندلير_اجينتو_11_ي_لانج_سلسلة_هاندلير": "agento11y_langchain.handler.Agento11yLangChainHandler",
    "مكتبة_هاندلير_اجينتو_11_ي_لانج_سلسلة_هاندلير_عند_تشات_موديل_بدء": "agento11y_langchain.handler.Agento11yLangChainHandler.on_chat_model_start",
    "مكتبة_هاندلير_اجينتو_11_ي_لانج_سلسلة_هاندلير_عند_تول_بدء": "agento11y_langchain.handler.Agento11yLangChainHandler.on_tool_start",
    "مكتبة_هاندلير_اجينتو_11_ي_لانج_سلسلة_هاندلير_عند_تول_خطأ": "agento11y_langchain.handler.Agento11yLangChainHandler.on_tool_error",
    "مكتبة_هاندلير_اجينتو_11_ي_لانج_سلسلة_هاندلير_عند_تول_نهاية": "agento11y_langchain.handler.Agento11yLangChainHandler.on_tool_end",
    "مكتبة_هاندلير_اجينتو_11_ي_لانج_سلسلة_هاندلير_عند_ريتريفير_بدء": "agento11y_langchain.handler.Agento11yLangChainHandler.on_retriever_start",
    "مكتبة_هاندلير_اجينتو_11_ي_لانج_سلسلة_هاندلير_عند_ريتريفير_خطأ": "agento11y_langchain.handler.Agento11yLangChainHandler.on_retriever_error",
    "مكتبة_هاندلير_اجينتو_11_ي_لانج_سلسلة_هاندلير_عند_ريتريفير_نهاية": "agento11y_langchain.handler.Agento11yLangChainHandler.on_retriever_end",
    "مكتبة_هاندلير_اجينتو_11_ي_لانج_سلسلة_هاندلير_عند_سلسلة_بدء": "agento11y_langchain.handler.Agento11yLangChainHandler.on_chain_start",
    "مكتبة_هاندلير_اجينتو_11_ي_لانج_سلسلة_هاندلير_عند_سلسلة_خطأ": "agento11y_langchain.handler.Agento11yLangChainHandler.on_chain_error",
    "مكتبة_هاندلير_اجينتو_11_ي_لانج_سلسلة_هاندلير_عند_سلسلة_نهاية": "agento11y_langchain.handler.Agento11yLangChainHandler.on_chain_end",
    "مكتبة_هاندلير_اجينتو_11_ي_لانج_سلسلة_هاندلير_عند_لم_بدء": "agento11y_langchain.handler.Agento11yLangChainHandler.on_llm_start",
    "مكتبة_هاندلير_اجينتو_11_ي_لانج_سلسلة_هاندلير_عند_لم_جديد_توكين": "agento11y_langchain.handler.Agento11yLangChainHandler.on_llm_new_token",
    "مكتبة_هاندلير_اجينتو_11_ي_لانج_سلسلة_هاندلير_عند_لم_خطأ": "agento11y_langchain.handler.Agento11yLangChainHandler.on_llm_error",
    "مكتبة_هاندلير_اجينتو_11_ي_لانج_سلسلة_هاندلير_عند_لم_نهاية": "agento11y_langchain.handler.Agento11yLangChainHandler.on_llm_end",
    "مكتبة_ويث_اجينتو_11_ي_لانجتشين_كالباكس": "agento11y_langchain.with_agento11y_langchain_callbacks",
}

AGENTO11Y_LANGCHAIN_CONSTS = {
}

IMPORT_MODULES = ['agento11y_langchain', 'agento11y_langchain.handler']
IMPORT_CHECK = r"(?<![\w.])(?:agento11y_langchain)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AGENTO11Y_LANGCHAIN_HELP = [
    "# agento11y_langchain - مكتبة agento11y_langchain للغة APL",
]

_AGENTO11Y_LANGCHAIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _agento11y_langchain_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AGENTO11Y_LANGCHAIN_CONSTS:
        return AGENTO11Y_LANGCHAIN_CONSTS[word]
    if word in AGENTO11Y_LANGCHAIN_FUNCS:
        return AGENTO11Y_LANGCHAIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AGENTO11Y_LANGCHAIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AGENTO11Y_LANGCHAIN_TOKEN.sub(_agento11y_langchain_replace, text)
