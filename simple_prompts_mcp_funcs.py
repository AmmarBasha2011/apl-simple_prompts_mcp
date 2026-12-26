"""مولّد تلقائياً — مكتبة simple_prompts_mcp لـ APL.

مكتبة simple_prompts_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية simple_prompts_mcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIMPLE_PROMPTS_MCP_FUNCS = {
    "مكتبة_جلب_برومبت_جد_برومبت": "simple_prompts_mcp.get_prompt.find_prompt",
    "مكتبة_جلب_برومبت_جد_تارجيت_برومبت": "simple_prompts_mcp.get_prompt.find_target_prompt",
    "مكتبة_جلب_برومبت_جلب_برومبت": "simple_prompts_mcp.get_prompt.get_prompt",
    "مكتبة_جلب_برومبت_جينيرات_نص": "simple_prompts_mcp.get_prompt.generate_text",
    "مكتبة_سيرفير_جلب_برومبت": "simple_prompts_mcp.server.get_prompt",
    "مكتبة_سيرفير_شغّل": "simple_prompts_mcp.server.run",
    "مكتبة_سيرفير_قائمة_برومبتس": "simple_prompts_mcp.server.list_prompts",
    "مكتبة_سيرفير_قائمة_تولس": "simple_prompts_mcp.server.list_tools",
    "مكتبة_سيرفير_قائمة_ريساورسيس": "simple_prompts_mcp.server.list_resources",
    "مكتبة_قائمة_برومبتس_حمّل_برومبت": "simple_prompts_mcp.list_prompts.load_prompt",
    "مكتبة_قائمة_برومبتس_قائمة_برومبتس": "simple_prompts_mcp.list_prompts.list_prompts",
    "مكتبة_موديلس_سافيد_برومبت": "simple_prompts_mcp.models.SavedPrompt",
    "مكتبة_موديلس_سافيد_برومبت_كونفيرت": "simple_prompts_mcp.models.SavedPrompt.convert",
    "مكتبة_موديلس_سيتينجس": "simple_prompts_mcp.models.Settings",
    "مكتبة_موديلس_ينفيرونمينت_فاريابليس": "simple_prompts_mcp.models.EnvironmentVariables",
    "مكتبة_مين": "simple_prompts_mcp.main",
    "مكتبة_وتيلس_جلب_برومبت_ملف_باثس": "simple_prompts_mcp.utils.get_prompt_file_paths",
    "مكتبة_وتيلس_جلب_لوجير": "simple_prompts_mcp.utils.get_logger",
    "مكتبة_وتيلس_خطأ_مزخرف": "simple_prompts_mcp.utils.error_decorator",
    "مكتبة_وتيلس_ريسولف_برومبتس_دير": "simple_prompts_mcp.utils.resolve_prompts_dir",
    "مكتبة_يكسيبتيونس_نوت_فاوند_برومبت": "simple_prompts_mcp.exceptions.NotFoundPrompt",
}

SIMPLE_PROMPTS_MCP_CONSTS = {
    "مكتبة_سيرفير_DEBUG": "simple_prompts_mcp.server.DEBUG",
    "مكتبة_وتيلس_DEBUG": "simple_prompts_mcp.utils.DEBUG",
}

IMPORT_MODULES = ['simple_prompts_mcp', 'simple_prompts_mcp.exceptions', 'simple_prompts_mcp.get_prompt', 'simple_prompts_mcp.list_prompts', 'simple_prompts_mcp.models', 'simple_prompts_mcp.server', 'simple_prompts_mcp.utils']
IMPORT_CHECK = r"(?<![\w.])(?:simple_prompts_mcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIMPLE_PROMPTS_MCP_HELP = [
    "# simple_prompts_mcp - مكتبة simple_prompts_mcp للغة APL",
]

_SIMPLE_PROMPTS_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _simple_prompts_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIMPLE_PROMPTS_MCP_CONSTS:
        return SIMPLE_PROMPTS_MCP_CONSTS[word]
    if word in SIMPLE_PROMPTS_MCP_FUNCS:
        return SIMPLE_PROMPTS_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIMPLE_PROMPTS_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIMPLE_PROMPTS_MCP_TOKEN.sub(_simple_prompts_mcp_replace, text)
