"""Create a test database, install the accounting modules and a EUR bank journal. Local test values only."""
import sys
import time
import xmlrpc.client as xc

URL, DB, LOGIN, PWD = "http://localhost:18069", "n43test", "admin", "admin"
MODULES = ["account", "account_statement_base", "account_statement_import_base"]


def main() -> None:
    db = xc.ServerProxy(f"{URL}/xmlrpc/2/db")
    if DB not in db.list():
        db.create_database("admin", DB, False, "es_ES", PWD, LOGIN, "ES")
    uid = xc.ServerProxy(f"{URL}/xmlrpc/2/common").authenticate(DB, LOGIN, PWD, {})
    obj = xc.ServerProxy(f"{URL}/xmlrpc/2/object")
    call = lambda m, f, *a, **k: obj.execute_kw(DB, uid, PWD, m, f, list(a), k)  # noqa: E731
    mods = call("ir.module.module", "search_read", [("name", "in", MODULES)], fields=["name", "state"])
    todo = [m["id"] for m in mods if m["state"] != "installed"]
    missing = set(MODULES) - {m["name"] for m in mods}
    if missing:
        sys.exit(f"modules not found (addons path?): {sorted(missing)}")
    if todo:
        call("ir.module.module", "button_immediate_install", todo)
    for group in ("group_account_manager", "group_account_user"):  # statement lines need "Show Full Accounting Features"
        gid = call("ir.model.data", "check_object_reference", "account", group)[1]
        call("res.users", "write", [uid], {"groups_id": [(4, gid)]})
    if not call("account.journal", "search", [("code", "=", "BNK1")]):
        call("account.journal", "create", {"name": "Bank", "code": "BNK1", "type": "bank"})
    j = call("account.journal", "search_read", [("code", "=", "BNK1")], fields=["name", "currency_id", "company_id"])
    co = call("res.company", "read", [j[0]["company_id"][0]], fields=["currency_id"])
    print("journal:", j[0]["name"], "company currency:", co[0]["currency_id"][1])


if __name__ == "__main__":
    main()
