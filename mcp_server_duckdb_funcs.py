"""مولّد تلقائياً — مكتبة mcp_server_duckdb لـ APL.

مكتبة mcp_server_duckdb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcp_server_duckdb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MCP_SERVER_DUCKDB_FUNCS = {
    "مكتبة_إعداد_إعداد": "mcp_server_duckdb.config.Config",
    "مكتبة_إعداد_إعداد_فروم_ارجومينتس": "mcp_server_duckdb.config.Config.from_arguments",
    "مكتبة_سيرفير_دوك_DB_داتاباس": "mcp_server_duckdb.server.DuckDBDatabase",
    "مكتبة_سيرفير_دوك_DB_داتاباس_كونيكت": "mcp_server_duckdb.server.DuckDBDatabase.connect",
    "مكتبة_سيرفير_دوك_DB_داتاباس_يكسيكوت_كويري": "mcp_server_duckdb.server.DuckDBDatabase.execute_query",
    "مكتبة_سيرفير_مين": "mcp_server_duckdb.server.main",
    "مكتبة_مين": "mcp_server_duckdb.main",
}

MCP_SERVER_DUCKDB_CONSTS = {
}

IMPORT_MODULES = ['mcp_server_duckdb', 'mcp_server_duckdb.config', 'mcp_server_duckdb.server']
IMPORT_CHECK = r"(?<![\w.])(?:mcp_server_duckdb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MCP_SERVER_DUCKDB_HELP = [
    "# mcp_server_duckdb - مكتبة mcp_server_duckdb للغة APL",
]

_MCP_SERVER_DUCKDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mcp_server_duckdb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MCP_SERVER_DUCKDB_CONSTS:
        return MCP_SERVER_DUCKDB_CONSTS[word]
    if word in MCP_SERVER_DUCKDB_FUNCS:
        return MCP_SERVER_DUCKDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MCP_SERVER_DUCKDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MCP_SERVER_DUCKDB_TOKEN.sub(_mcp_server_duckdb_replace, text)
