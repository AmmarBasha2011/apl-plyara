"""مولّد تلقائياً — مكتبة plyara لـ APL.

مكتبة ply للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ply، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLYARA_FUNCS = {
    "بلي_كب_CPP_ينتيجير": "ply.cpp.CPP_INTEGER",
    "بلي_كب_بريبروسيسور": "ply.cpp.Preprocessor",
    "بلي_كب_بريبروسيسور_أضف_مسار": "ply.cpp.Preprocessor.add_path",
    "بلي_كب_بريبروسيسور_بارس": "ply.cpp.Preprocessor.parse",
    "بلي_كب_بريبروسيسور_بارسيجين": "ply.cpp.Preprocessor.parsegen",
    "بلي_كب_بريبروسيسور_تضمين": "ply.cpp.Preprocessor.include",
    "بلي_كب_بريبروسيسور_توكين": "ply.cpp.Preprocessor.token",
    "بلي_كب_بريبروسيسور_توكينستريب": "ply.cpp.Preprocessor.tokenstrip",
    "بلي_كب_بريبروسيسور_توكينيز": "ply.cpp.Preprocessor.tokenize",
    "بلي_كب_بريبروسيسور_جمّع_أسطر": "ply.cpp.Preprocessor.group_lines",
    "بلي_كب_بريبروسيسور_خطأ": "ply.cpp.Preprocessor.error",
    "بلي_كب_بريبروسيسور_ديفين": "ply.cpp.Preprocessor.define",
    "بلي_كب_بريبروسيسور_كوليكت_ارجس": "ply.cpp.Preprocessor.collect_args",
    "بلي_كب_بريبروسيسور_ليكسبروب": "ply.cpp.Preprocessor.lexprobe",
    "بلي_كب_بريبروسيسور_ماكرو_بريسكان": "ply.cpp.Preprocessor.macro_prescan",
    "بلي_كب_بريبروسيسور_ماكرو_يكسباند_ارجس": "ply.cpp.Preprocessor.macro_expand_args",
    "بلي_كب_بريبروسيسور_ونديف": "ply.cpp.Preprocessor.undef",
    "بلي_كب_بريبروسيسور_يفاليكسبر": "ply.cpp.Preprocessor.evalexpr",
    "بلي_كب_بريبروسيسور_يكسباند_ماكروس": "ply.cpp.Preprocessor.expand_macros",
    "بلي_كب_ت_CPP_CHAR": "ply.cpp.t_CPP_CHAR",
    "بلي_كب_ت_CPP_WS": "ply.cpp.t_CPP_WS",
    "بلي_كب_ت_CPP_كومينت1": "ply.cpp.t_CPP_COMMENT1",
    "بلي_كب_ت_CPP_كومينت2": "ply.cpp.t_CPP_COMMENT2",
    "بلي_كب_ت_CPP_نص": "ply.cpp.t_CPP_STRING",
    "بلي_كب_ت_خطأ": "ply.cpp.t_error",
    "بلي_كب_تريجراف": "ply.cpp.trigraph",
    "بلي_كب_ماكرو": "ply.cpp.Macro",
    "بلي_كتوكينس_ت_كبكومينت": "ply.ctokens.t_CPPCOMMENT",
    "بلي_كتوكينس_ت_كومينت": "ply.ctokens.t_COMMENT",
    "بلي_ليكس_TOKEN": "ply.lex.TOKEN",
    "بلي_ليكس_بلي_لوجير": "ply.lex.PlyLogger",
    "بلي_ليكس_بلي_لوجير_خطأ": "ply.lex.PlyLogger.error",
    "بلي_ليكس_بلي_لوجير_ديبوج": "ply.lex.PlyLogger.debug",
    "بلي_ليكس_بلي_لوجير_كريتيكال": "ply.lex.PlyLogger.critical",
    "بلي_ليكس_بلي_لوجير_معلومات": "ply.lex.PlyLogger.info",
    "بلي_ليكس_بلي_لوجير_وارنينج": "ply.lex.PlyLogger.warning",
    "بلي_ليكس_جلب_كالير_مودول_قاموس": "ply.lex.get_caller_module_dict",
    "بلي_ليكس_رونمين": "ply.lex.runmain",
    "بلي_ليكس_ليكس": "ply.lex.lex",
    "بلي_ليكس_ليكس_توكين": "ply.lex.LexToken",
    "بلي_ليكس_ليكس_خطأ": "ply.lex.LexError",
    "بلي_ليكس_ليكسير": "ply.lex.Lexer",
    "بلي_ليكس_ليكسير_اسحب_حالة": "ply.lex.Lexer.pop_state",
    "بلي_ليكس_ليكسير_بداية": "ply.lex.Lexer.begin",
    "بلي_ليكس_ليكسير_بوش_حالة": "ply.lex.Lexer.push_state",
    "بلي_ليكس_ليكسير_توكين": "ply.lex.Lexer.token",
    "بلي_ليكس_ليكسير_ريفليكت": "ply.lex.LexerReflect",
    "بلي_ليكس_ليكسير_ريفليكت_جلب_توكينس": "ply.lex.LexerReflect.get_tokens",
    "بلي_ليكس_ليكسير_ريفليكت_جلب_روليس": "ply.lex.LexerReflect.get_rules",
    "بلي_ليكس_ليكسير_ريفليكت_جلب_ستاتيس": "ply.lex.LexerReflect.get_states",
    "بلي_ليكس_ليكسير_ريفليكت_جلب_كل": "ply.lex.LexerReflect.get_all",
    "بلي_ليكس_ليكسير_ريفليكت_جلب_ليتيرالس": "ply.lex.LexerReflect.get_literals",
    "بلي_ليكس_ليكسير_ريفليكت_فاليدات_توكينس": "ply.lex.LexerReflect.validate_tokens",
    "بلي_ليكس_ليكسير_ريفليكت_فاليدات_روليس": "ply.lex.LexerReflect.validate_rules",
    "بلي_ليكس_ليكسير_ريفليكت_فاليدات_كل": "ply.lex.LexerReflect.validate_all",
    "بلي_ليكس_ليكسير_ريفليكت_فاليدات_ليتيرالس": "ply.lex.LexerReflect.validate_literals",
    "بلي_ليكس_ليكسير_ريفليكت_فاليدات_مودول": "ply.lex.LexerReflect.validate_module",
    "بلي_ليكس_ليكسير_سكيب": "ply.lex.Lexer.skip",
    "بلي_ليكس_ليكسير_كلون": "ply.lex.Lexer.clone",
    "بلي_ليكس_ليكسير_كورينت_حالة": "ply.lex.Lexer.current_state",
    "بلي_ليكس_ليكسير_ينبوت": "ply.lex.Lexer.input",
    "بلي_ياك_LALR_خطأ": "ply.yacc.LALRError",
    "بلي_ياك_LR_بارسير": "ply.yacc.LRParser",
    "بلي_ياك_LR_بارسير_بارس": "ply.yacc.LRParser.parse",
    "بلي_ياك_LR_بارسير_ديسابل_ديفاولتيد_ستاتيس": "ply.yacc.LRParser.disable_defaulted_states",
    "بلي_ياك_LR_بارسير_ريستارت": "ply.yacc.LRParser.restart",
    "بلي_ياك_LR_بارسير_ضبط_ديفاولتيد_ستاتيس": "ply.yacc.LRParser.set_defaulted_states",
    "بلي_ياك_LR_بارسير_يروك": "ply.yacc.LRParser.errok",
    "بلي_ياك_LR_تابل": "ply.yacc.LRTable",
    "بلي_ياك_LR_تابل_أضف_لالر_لوكاهيدس": "ply.yacc.LRTable.add_lalr_lookaheads",
    "بلي_ياك_LR_تابل_أضف_لوكاهيدس": "ply.yacc.LRTable.add_lookaheads",
    "بلي_ياك_LR_تابل_بيند_كالابليس": "ply.yacc.LRTable.bind_callables",
    "بلي_ياك_LR_تابل_جد_نونتيرمينال_ترانسيتيونس": "ply.yacc.LRTable.find_nonterminal_transitions",
    "بلي_ياك_LR_تابل_در_ريلاتيون": "ply.yacc.LRTable.dr_relation",
    "بلي_ياك_LR_تابل_ريدس_ريلاتيون": "ply.yacc.LRTable.reads_relation",
    "بلي_ياك_LR_تابل_كومبوت_اقرأ_سيتس": "ply.yacc.LRTable.compute_read_sets",
    "بلي_ياك_LR_تابل_كومبوت_فولو_سيتس": "ply.yacc.LRTable.compute_follow_sets",
    "بلي_ياك_LR_تابل_كومبوت_لوكباك_ينكلوديس": "ply.yacc.LRTable.compute_lookback_includes",
    "بلي_ياك_LR_تابل_كومبوت_نولابل_نونتيرمينالس": "ply.yacc.LRTable.compute_nullable_nonterminals",
    "بلي_ياك_LR_تابل_لر_0_جوتو": "ply.yacc.LRTable.lr0_goto",
    "بلي_ياك_LR_تابل_لر_0_عناصر": "ply.yacc.LRTable.lr0_items",
    "بلي_ياك_LR_تابل_لر_0_كلوسور": "ply.yacc.LRTable.lr0_closure",
    "بلي_ياك_LR_تابل_لر_بارس_تابل": "ply.yacc.LRTable.lr_parse_table",
    "بلي_ياك_LR_عنصر": "ply.yacc.LRItem",
    "بلي_ياك_بارس_جرامار": "ply.yacc.parse_grammar",
    "بلي_ياك_بارسير_ريفليكت": "ply.yacc.ParserReflect",
    "بلي_ياك_بارسير_ريفليكت_جلب_بدء": "ply.yacc.ParserReflect.get_start",
    "بلي_ياك_بارسير_ريفليكت_جلب_بريسيدينك": "ply.yacc.ParserReflect.get_precedence",
    "بلي_ياك_بارسير_ريفليكت_جلب_بفونكتيونس": "ply.yacc.ParserReflect.get_pfunctions",
    "بلي_ياك_بارسير_ريفليكت_جلب_توكينس": "ply.yacc.ParserReflect.get_tokens",
    "بلي_ياك_بارسير_ريفليكت_جلب_خطأ_فونك": "ply.yacc.ParserReflect.get_error_func",
    "بلي_ياك_بارسير_ريفليكت_جلب_كل": "ply.yacc.ParserReflect.get_all",
    "بلي_ياك_بارسير_ريفليكت_سيجناتور": "ply.yacc.ParserReflect.signature",
    "بلي_ياك_بارسير_ريفليكت_فاليدات_بدء": "ply.yacc.ParserReflect.validate_start",
    "بلي_ياك_بارسير_ريفليكت_فاليدات_بريسيدينك": "ply.yacc.ParserReflect.validate_precedence",
    "بلي_ياك_بارسير_ريفليكت_فاليدات_بفونكتيونس": "ply.yacc.ParserReflect.validate_pfunctions",
    "بلي_ياك_بارسير_ريفليكت_فاليدات_توكينس": "ply.yacc.ParserReflect.validate_tokens",
    "بلي_ياك_بارسير_ريفليكت_فاليدات_خطأ_فونك": "ply.yacc.ParserReflect.validate_error_func",
    "بلي_ياك_بارسير_ريفليكت_فاليدات_كل": "ply.yacc.ParserReflect.validate_all",
    "بلي_ياك_بارسير_ريفليكت_فاليدات_مودوليس": "ply.yacc.ParserReflect.validate_modules",
    "بلي_ياك_برودوكتيون": "ply.yacc.Production",
    "بلي_ياك_برودوكتيون_بيند": "ply.yacc.Production.bind",
    "بلي_ياك_برودوكتيون_لر_عنصر": "ply.yacc.Production.lr_item",
    "بلي_ياك_بلي_لوجير": "ply.yacc.PlyLogger",
    "بلي_ياك_بلي_لوجير_خطأ": "ply.yacc.PlyLogger.error",
    "بلي_ياك_بلي_لوجير_ديبوج": "ply.yacc.PlyLogger.debug",
    "بلي_ياك_بلي_لوجير_كريتيكال": "ply.yacc.PlyLogger.critical",
    "بلي_ياك_بلي_لوجير_معلومات": "ply.yacc.PlyLogger.info",
    "بلي_ياك_بلي_لوجير_وارنينج": "ply.yacc.PlyLogger.warning",
    "بلي_ياك_ترافيرس": "ply.yacc.traverse",
    "بلي_ياك_جرامار": "ply.yacc.Grammar",
    "بلي_ياك_جرامار_أضف_برودوكتيون": "ply.yacc.Grammar.add_production",
    "بلي_ياك_جرامار_بويلد_لريتيمس": "ply.yacc.Grammar.build_lritems",
    "بلي_ياك_جرامار_جد_ونريتشابل": "ply.yacc.Grammar.find_unreachable",
    "بلي_ياك_جرامار_خطأ": "ply.yacc.GrammarError",
    "بلي_ياك_جرامار_ضبط_بدء": "ply.yacc.Grammar.set_start",
    "بلي_ياك_جرامار_ضبط_بريسيدينك": "ply.yacc.Grammar.set_precedence",
    "بلي_ياك_جرامار_كومبوت_أول": "ply.yacc.Grammar.compute_first",
    "بلي_ياك_جرامار_كومبوت_فولو": "ply.yacc.Grammar.compute_follow",
    "بلي_ياك_جرامار_ونديفينيد_سيمبولس": "ply.yacc.Grammar.undefined_symbols",
    "بلي_ياك_جرامار_ونوسيد_بريسيدينك": "ply.yacc.Grammar.unused_precedence",
    "بلي_ياك_جرامار_ونوسيد_تيرمينالس": "ply.yacc.Grammar.unused_terminals",
    "بلي_ياك_جرامار_ونوسيد_روليس": "ply.yacc.Grammar.unused_rules",
    "بلي_ياك_جرامار_ينفينيت_سيكليس": "ply.yacc.Grammar.infinite_cycles",
    "بلي_ياك_جلب_كالير_مودول_قاموس": "ply.yacc.get_caller_module_dict",
    "بلي_ياك_ديجراف": "ply.yacc.digraph",
    "بلي_ياك_ريغتموست_تيرمينال": "ply.yacc.rightmost_terminal",
    "بلي_ياك_فورمات_ستاك_ينتري": "ply.yacc.format_stack_entry",
    "بلي_ياك_فورمات_نتيجة": "ply.yacc.format_result",
    "بلي_ياك_نول_لوجير": "ply.yacc.NullLogger",
    "بلي_ياك_ياك": "ply.yacc.yacc",
    "بلي_ياك_ياك_برودوكتيون": "ply.yacc.YaccProduction",
    "بلي_ياك_ياك_برودوكتيون_خطأ": "ply.yacc.YaccProduction.error",
    "بلي_ياك_ياك_برودوكتيون_ضبط_ليكسبوس": "ply.yacc.YaccProduction.set_lexpos",
    "بلي_ياك_ياك_برودوكتيون_ضبط_لينينو": "ply.yacc.YaccProduction.set_lineno",
    "بلي_ياك_ياك_برودوكتيون_ليكسبان": "ply.yacc.YaccProduction.lexspan",
    "بلي_ياك_ياك_برودوكتيون_ليكسبوس": "ply.yacc.YaccProduction.lexpos",
    "بلي_ياك_ياك_برودوكتيون_لينيسبان": "ply.yacc.YaccProduction.linespan",
    "بلي_ياك_ياك_برودوكتيون_لينينو": "ply.yacc.YaccProduction.lineno",
    "بلي_ياك_ياك_خطأ": "ply.yacc.YaccError",
    "بلي_ياك_ياك_سيمبول": "ply.yacc.YaccSymbol",
    "بلي_يجين_جلب_ساورك_مدى": "ply.ygen.get_source_range",
    "بلي_يجين_صفّي_سيكتيون": "ply.ygen.filter_section",
    "بلي_يجين_مين": "ply.ygen.main",
}

PLYARA_CONSTS = {
    "بلي_ياك_ماكسينت": "ply.yacc.MAXINT",
}

IMPORT_MODULES = ['ply', 'ply.cpp', 'ply.ctokens', 'ply.lex', 'ply.yacc', 'ply.ygen']
IMPORT_CHECK = r"(?<![\w.])(?:ply)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLYARA_HELP = [
    "# plyara - مكتبة ply للغة APL",
]

_PLYARA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _plyara_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLYARA_CONSTS:
        return PLYARA_CONSTS[word]
    if word in PLYARA_FUNCS:
        return PLYARA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLYARA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLYARA_TOKEN.sub(_plyara_replace, text)
