# مكتبة plyara للغة APL

مكتبة ply للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ply`.

## التثبيت

```
عمار مكتبة تحميل plyara
```

أو من داخل مشروعك:

```apl
استورد ply
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ply`، فلازم تكون متسطبة:

```
pip install plyara
```

## الكلمات اللي بتضيفها

**145 عنصراً عربياً** (الدوال: 144، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بلي_كب_CPP_ينتيجير` | `ply.cpp.CPP_INTEGER` | دالة |
| `بلي_كب_بريبروسيسور` | `ply.cpp.Preprocessor` | دالة |
| `بلي_كب_بريبروسيسور_أضف_مسار` | `ply.cpp.Preprocessor.add_path` | دالة |
| `بلي_كب_بريبروسيسور_بارس` | `ply.cpp.Preprocessor.parse` | دالة |
| `بلي_كب_بريبروسيسور_بارسيجين` | `ply.cpp.Preprocessor.parsegen` | دالة |
| `بلي_كب_بريبروسيسور_تضمين` | `ply.cpp.Preprocessor.include` | دالة |
| `بلي_كب_بريبروسيسور_توكين` | `ply.cpp.Preprocessor.token` | دالة |
| `بلي_كب_بريبروسيسور_توكينستريب` | `ply.cpp.Preprocessor.tokenstrip` | دالة |
| `بلي_كب_بريبروسيسور_توكينيز` | `ply.cpp.Preprocessor.tokenize` | دالة |
| `بلي_كب_بريبروسيسور_جمّع_أسطر` | `ply.cpp.Preprocessor.group_lines` | دالة |
| `بلي_كب_بريبروسيسور_خطأ` | `ply.cpp.Preprocessor.error` | دالة |
| `بلي_كب_بريبروسيسور_ديفين` | `ply.cpp.Preprocessor.define` | دالة |
| `بلي_كب_بريبروسيسور_كوليكت_ارجس` | `ply.cpp.Preprocessor.collect_args` | دالة |
| `بلي_كب_بريبروسيسور_ليكسبروب` | `ply.cpp.Preprocessor.lexprobe` | دالة |
| `بلي_كب_بريبروسيسور_ماكرو_بريسكان` | `ply.cpp.Preprocessor.macro_prescan` | دالة |
| `بلي_كب_بريبروسيسور_ماكرو_يكسباند_ارجس` | `ply.cpp.Preprocessor.macro_expand_args` | دالة |
| `بلي_كب_بريبروسيسور_ونديف` | `ply.cpp.Preprocessor.undef` | دالة |
| `بلي_كب_بريبروسيسور_يفاليكسبر` | `ply.cpp.Preprocessor.evalexpr` | دالة |
| `بلي_كب_بريبروسيسور_يكسباند_ماكروس` | `ply.cpp.Preprocessor.expand_macros` | دالة |
| `بلي_كب_ت_CPP_CHAR` | `ply.cpp.t_CPP_CHAR` | دالة |
| `بلي_كب_ت_CPP_WS` | `ply.cpp.t_CPP_WS` | دالة |
| `بلي_كب_ت_CPP_كومينت1` | `ply.cpp.t_CPP_COMMENT1` | دالة |
| `بلي_كب_ت_CPP_كومينت2` | `ply.cpp.t_CPP_COMMENT2` | دالة |
| `بلي_كب_ت_CPP_نص` | `ply.cpp.t_CPP_STRING` | دالة |
| `بلي_كب_ت_خطأ` | `ply.cpp.t_error` | دالة |
| `بلي_كب_تريجراف` | `ply.cpp.trigraph` | دالة |
| `بلي_كب_ماكرو` | `ply.cpp.Macro` | دالة |
| `بلي_كتوكينس_ت_كبكومينت` | `ply.ctokens.t_CPPCOMMENT` | دالة |
| `بلي_كتوكينس_ت_كومينت` | `ply.ctokens.t_COMMENT` | دالة |
| `بلي_ليكس_TOKEN` | `ply.lex.TOKEN` | دالة |
| `بلي_ليكس_بلي_لوجير` | `ply.lex.PlyLogger` | دالة |
| `بلي_ليكس_بلي_لوجير_خطأ` | `ply.lex.PlyLogger.error` | دالة |
| `بلي_ليكس_بلي_لوجير_ديبوج` | `ply.lex.PlyLogger.debug` | دالة |
| `بلي_ليكس_بلي_لوجير_كريتيكال` | `ply.lex.PlyLogger.critical` | دالة |
| `بلي_ليكس_بلي_لوجير_معلومات` | `ply.lex.PlyLogger.info` | دالة |
| `بلي_ليكس_بلي_لوجير_وارنينج` | `ply.lex.PlyLogger.warning` | دالة |
| `بلي_ليكس_جلب_كالير_مودول_قاموس` | `ply.lex.get_caller_module_dict` | دالة |
| `بلي_ليكس_رونمين` | `ply.lex.runmain` | دالة |
| `بلي_ليكس_ليكس` | `ply.lex.lex` | دالة |
| `بلي_ليكس_ليكس_توكين` | `ply.lex.LexToken` | دالة |
| `بلي_ليكس_ليكس_خطأ` | `ply.lex.LexError` | دالة |
| `بلي_ليكس_ليكسير` | `ply.lex.Lexer` | دالة |
| `بلي_ليكس_ليكسير_اسحب_حالة` | `ply.lex.Lexer.pop_state` | دالة |
| `بلي_ليكس_ليكسير_بداية` | `ply.lex.Lexer.begin` | دالة |
| `بلي_ليكس_ليكسير_بوش_حالة` | `ply.lex.Lexer.push_state` | دالة |
| `بلي_ليكس_ليكسير_توكين` | `ply.lex.Lexer.token` | دالة |
| `بلي_ليكس_ليكسير_ريفليكت` | `ply.lex.LexerReflect` | دالة |
| `بلي_ليكس_ليكسير_ريفليكت_جلب_توكينس` | `ply.lex.LexerReflect.get_tokens` | دالة |
| `بلي_ليكس_ليكسير_ريفليكت_جلب_روليس` | `ply.lex.LexerReflect.get_rules` | دالة |
| `بلي_ليكس_ليكسير_ريفليكت_جلب_ستاتيس` | `ply.lex.LexerReflect.get_states` | دالة |
| `بلي_ليكس_ليكسير_ريفليكت_جلب_كل` | `ply.lex.LexerReflect.get_all` | دالة |
| `بلي_ليكس_ليكسير_ريفليكت_جلب_ليتيرالس` | `ply.lex.LexerReflect.get_literals` | دالة |
| `بلي_ليكس_ليكسير_ريفليكت_فاليدات_توكينس` | `ply.lex.LexerReflect.validate_tokens` | دالة |
| `بلي_ليكس_ليكسير_ريفليكت_فاليدات_روليس` | `ply.lex.LexerReflect.validate_rules` | دالة |
| `بلي_ليكس_ليكسير_ريفليكت_فاليدات_كل` | `ply.lex.LexerReflect.validate_all` | دالة |
| `بلي_ليكس_ليكسير_ريفليكت_فاليدات_ليتيرالس` | `ply.lex.LexerReflect.validate_literals` | دالة |
| `بلي_ليكس_ليكسير_ريفليكت_فاليدات_مودول` | `ply.lex.LexerReflect.validate_module` | دالة |
| `بلي_ليكس_ليكسير_سكيب` | `ply.lex.Lexer.skip` | دالة |
| `بلي_ليكس_ليكسير_كلون` | `ply.lex.Lexer.clone` | دالة |
| `بلي_ليكس_ليكسير_كورينت_حالة` | `ply.lex.Lexer.current_state` | دالة |
| `بلي_ليكس_ليكسير_ينبوت` | `ply.lex.Lexer.input` | دالة |
| `بلي_ياك_LALR_خطأ` | `ply.yacc.LALRError` | دالة |
| `بلي_ياك_LR_بارسير` | `ply.yacc.LRParser` | دالة |
| `بلي_ياك_LR_بارسير_بارس` | `ply.yacc.LRParser.parse` | دالة |
| `بلي_ياك_LR_بارسير_ديسابل_ديفاولتيد_ستاتيس` | `ply.yacc.LRParser.disable_defaulted_states` | دالة |
| `بلي_ياك_LR_بارسير_ريستارت` | `ply.yacc.LRParser.restart` | دالة |
| `بلي_ياك_LR_بارسير_ضبط_ديفاولتيد_ستاتيس` | `ply.yacc.LRParser.set_defaulted_states` | دالة |
| `بلي_ياك_LR_بارسير_يروك` | `ply.yacc.LRParser.errok` | دالة |
| `بلي_ياك_LR_تابل` | `ply.yacc.LRTable` | دالة |
| `بلي_ياك_LR_تابل_أضف_لالر_لوكاهيدس` | `ply.yacc.LRTable.add_lalr_lookaheads` | دالة |
| `بلي_ياك_LR_تابل_أضف_لوكاهيدس` | `ply.yacc.LRTable.add_lookaheads` | دالة |
| `بلي_ياك_LR_تابل_بيند_كالابليس` | `ply.yacc.LRTable.bind_callables` | دالة |
| `بلي_ياك_LR_تابل_جد_نونتيرمينال_ترانسيتيونس` | `ply.yacc.LRTable.find_nonterminal_transitions` | دالة |
| `بلي_ياك_LR_تابل_در_ريلاتيون` | `ply.yacc.LRTable.dr_relation` | دالة |
| `بلي_ياك_LR_تابل_ريدس_ريلاتيون` | `ply.yacc.LRTable.reads_relation` | دالة |
| `بلي_ياك_LR_تابل_كومبوت_اقرأ_سيتس` | `ply.yacc.LRTable.compute_read_sets` | دالة |
| `بلي_ياك_LR_تابل_كومبوت_فولو_سيتس` | `ply.yacc.LRTable.compute_follow_sets` | دالة |
| `بلي_ياك_LR_تابل_كومبوت_لوكباك_ينكلوديس` | `ply.yacc.LRTable.compute_lookback_includes` | دالة |
| `بلي_ياك_LR_تابل_كومبوت_نولابل_نونتيرمينالس` | `ply.yacc.LRTable.compute_nullable_nonterminals` | دالة |
| `بلي_ياك_LR_تابل_لر_0_جوتو` | `ply.yacc.LRTable.lr0_goto` | دالة |
| `بلي_ياك_LR_تابل_لر_0_عناصر` | `ply.yacc.LRTable.lr0_items` | دالة |
| `بلي_ياك_LR_تابل_لر_0_كلوسور` | `ply.yacc.LRTable.lr0_closure` | دالة |
| `بلي_ياك_LR_تابل_لر_بارس_تابل` | `ply.yacc.LRTable.lr_parse_table` | دالة |
| `بلي_ياك_LR_عنصر` | `ply.yacc.LRItem` | دالة |
| `بلي_ياك_بارس_جرامار` | `ply.yacc.parse_grammar` | دالة |
| `بلي_ياك_بارسير_ريفليكت` | `ply.yacc.ParserReflect` | دالة |
| `بلي_ياك_بارسير_ريفليكت_جلب_بدء` | `ply.yacc.ParserReflect.get_start` | دالة |
| `بلي_ياك_بارسير_ريفليكت_جلب_بريسيدينك` | `ply.yacc.ParserReflect.get_precedence` | دالة |
| `بلي_ياك_بارسير_ريفليكت_جلب_بفونكتيونس` | `ply.yacc.ParserReflect.get_pfunctions` | دالة |
| `بلي_ياك_بارسير_ريفليكت_جلب_توكينس` | `ply.yacc.ParserReflect.get_tokens` | دالة |
| `بلي_ياك_بارسير_ريفليكت_جلب_خطأ_فونك` | `ply.yacc.ParserReflect.get_error_func` | دالة |
| `بلي_ياك_بارسير_ريفليكت_جلب_كل` | `ply.yacc.ParserReflect.get_all` | دالة |
| `بلي_ياك_بارسير_ريفليكت_سيجناتور` | `ply.yacc.ParserReflect.signature` | دالة |
| `بلي_ياك_بارسير_ريفليكت_فاليدات_بدء` | `ply.yacc.ParserReflect.validate_start` | دالة |
| `بلي_ياك_بارسير_ريفليكت_فاليدات_بريسيدينك` | `ply.yacc.ParserReflect.validate_precedence` | دالة |
| `بلي_ياك_بارسير_ريفليكت_فاليدات_بفونكتيونس` | `ply.yacc.ParserReflect.validate_pfunctions` | دالة |
| `بلي_ياك_بارسير_ريفليكت_فاليدات_توكينس` | `ply.yacc.ParserReflect.validate_tokens` | دالة |
| `بلي_ياك_بارسير_ريفليكت_فاليدات_خطأ_فونك` | `ply.yacc.ParserReflect.validate_error_func` | دالة |
| `بلي_ياك_بارسير_ريفليكت_فاليدات_كل` | `ply.yacc.ParserReflect.validate_all` | دالة |
| `بلي_ياك_بارسير_ريفليكت_فاليدات_مودوليس` | `ply.yacc.ParserReflect.validate_modules` | دالة |
| `بلي_ياك_برودوكتيون` | `ply.yacc.Production` | دالة |
| `بلي_ياك_برودوكتيون_بيند` | `ply.yacc.Production.bind` | دالة |
| `بلي_ياك_برودوكتيون_لر_عنصر` | `ply.yacc.Production.lr_item` | دالة |
| `بلي_ياك_بلي_لوجير` | `ply.yacc.PlyLogger` | دالة |
| `بلي_ياك_بلي_لوجير_خطأ` | `ply.yacc.PlyLogger.error` | دالة |
| `بلي_ياك_بلي_لوجير_ديبوج` | `ply.yacc.PlyLogger.debug` | دالة |
| `بلي_ياك_بلي_لوجير_كريتيكال` | `ply.yacc.PlyLogger.critical` | دالة |
| `بلي_ياك_بلي_لوجير_معلومات` | `ply.yacc.PlyLogger.info` | دالة |
| `بلي_ياك_بلي_لوجير_وارنينج` | `ply.yacc.PlyLogger.warning` | دالة |
| `بلي_ياك_ترافيرس` | `ply.yacc.traverse` | دالة |
| `بلي_ياك_جرامار` | `ply.yacc.Grammar` | دالة |
| `بلي_ياك_جرامار_أضف_برودوكتيون` | `ply.yacc.Grammar.add_production` | دالة |
| `بلي_ياك_جرامار_بويلد_لريتيمس` | `ply.yacc.Grammar.build_lritems` | دالة |
| `بلي_ياك_جرامار_جد_ونريتشابل` | `ply.yacc.Grammar.find_unreachable` | دالة |
| `بلي_ياك_جرامار_خطأ` | `ply.yacc.GrammarError` | دالة |
| `بلي_ياك_جرامار_ضبط_بدء` | `ply.yacc.Grammar.set_start` | دالة |
| `بلي_ياك_جرامار_ضبط_بريسيدينك` | `ply.yacc.Grammar.set_precedence` | دالة |
| `بلي_ياك_جرامار_كومبوت_أول` | `ply.yacc.Grammar.compute_first` | دالة |
| `بلي_ياك_جرامار_كومبوت_فولو` | `ply.yacc.Grammar.compute_follow` | دالة |
| `بلي_ياك_جرامار_ونديفينيد_سيمبولس` | `ply.yacc.Grammar.undefined_symbols` | دالة |
| `بلي_ياك_جرامار_ونوسيد_بريسيدينك` | `ply.yacc.Grammar.unused_precedence` | دالة |
| `بلي_ياك_جرامار_ونوسيد_تيرمينالس` | `ply.yacc.Grammar.unused_terminals` | دالة |
| `بلي_ياك_جرامار_ونوسيد_روليس` | `ply.yacc.Grammar.unused_rules` | دالة |
| `بلي_ياك_جرامار_ينفينيت_سيكليس` | `ply.yacc.Grammar.infinite_cycles` | دالة |
| `بلي_ياك_جلب_كالير_مودول_قاموس` | `ply.yacc.get_caller_module_dict` | دالة |
| `بلي_ياك_ديجراف` | `ply.yacc.digraph` | دالة |
| `بلي_ياك_ريغتموست_تيرمينال` | `ply.yacc.rightmost_terminal` | دالة |
| `بلي_ياك_فورمات_ستاك_ينتري` | `ply.yacc.format_stack_entry` | دالة |
| `بلي_ياك_فورمات_نتيجة` | `ply.yacc.format_result` | دالة |
| `بلي_ياك_نول_لوجير` | `ply.yacc.NullLogger` | دالة |
| `بلي_ياك_ياك` | `ply.yacc.yacc` | دالة |
| `بلي_ياك_ياك_برودوكتيون` | `ply.yacc.YaccProduction` | دالة |
| `بلي_ياك_ياك_برودوكتيون_خطأ` | `ply.yacc.YaccProduction.error` | دالة |
| `بلي_ياك_ياك_برودوكتيون_ضبط_ليكسبوس` | `ply.yacc.YaccProduction.set_lexpos` | دالة |
| `بلي_ياك_ياك_برودوكتيون_ضبط_لينينو` | `ply.yacc.YaccProduction.set_lineno` | دالة |
| `بلي_ياك_ياك_برودوكتيون_ليكسبان` | `ply.yacc.YaccProduction.lexspan` | دالة |
| `بلي_ياك_ياك_برودوكتيون_ليكسبوس` | `ply.yacc.YaccProduction.lexpos` | دالة |
| `بلي_ياك_ياك_برودوكتيون_لينيسبان` | `ply.yacc.YaccProduction.linespan` | دالة |
| `بلي_ياك_ياك_برودوكتيون_لينينو` | `ply.yacc.YaccProduction.lineno` | دالة |
| `بلي_ياك_ياك_خطأ` | `ply.yacc.YaccError` | دالة |
| `بلي_ياك_ياك_سيمبول` | `ply.yacc.YaccSymbol` | دالة |
| `بلي_يجين_جلب_ساورك_مدى` | `ply.ygen.get_source_range` | دالة |
| `بلي_يجين_صفّي_سيكتيون` | `ply.ygen.filter_section` | دالة |
| `بلي_يجين_مين` | `ply.ygen.main` | دالة |
| `بلي_ياك_ماكسينت` | `ply.yacc.MAXINT` | ثابت |
