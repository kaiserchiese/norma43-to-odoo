"""Print the statement lines stored in the test Odoo (read only)."""
import xmlrpc.client as xc

U, DB = "http://localhost:18069", "n43test"
uid = xc.ServerProxy(f"{U}/xmlrpc/2/common").authenticate(DB, "admin", "admin", {})
o = xc.ServerProxy(f"{U}/xmlrpc/2/object")
rows = o.execute_kw(DB, uid, "admin", "account.bank.statement.line", "search_read", [[]],
                    {"fields": ["date", "payment_ref", "amount", "partner_name", "narration", "transaction_type"],
                     "order": "date, id"})
for r in rows:
    print(r["date"], f"{r['amount']:>8.2f}", "|", r["payment_ref"], "|", r["partner_name"] or "-", "|", r["narration"] or "-")
print(len(rows), "lines, net", f"{sum(r['amount'] for r in rows):.2f}")
