# Test against a real Odoo

Run on 2026-12-09 with the push (XML-RPC) of this repository, HEAD of branch `odoo-live-test`, against throw-away Docker servers. All data is invented (`examples/`).

| | Odoo 17 | Odoo 18 |
|---|---|---|
| Image / server version | `odoo:17.0`, 17.0-20260908 | `odoo:18.0`, 18.0-20261112 |
| Database | `n43test`, created with country ES and language es_ES, company currency EUR, journal `BNK1` | same |
| Modules | `account`, OCA `account_statement_base` (account-reconcile 17.0), OCA `account_statement_import_base` (bank-statement-import 17.0) | same, branch 18.0 |
| Lines created | 8 (4 + 4) | 8 (4 + 4) |
| Re-push | 0 new, 4 already there, twice | same |
| USD file on EUR journal | refused, nothing written | same |
| Final balance in Odoo | 160,16 EUR (107,50 + 52,66, as the files add up) | same |
| Screenshot | [docs/img/odoo-17-statement-lines.png](img/odoo-17-statement-lines.png) | [docs/img/odoo-18-statement-lines.png](img/odoo-18-statement-lines.png) |

Same result on both versions, with no change to the push code.

## How to repeat it

```console
git clone --depth 1 -b 17.0 https://github.com/OCA/bank-statement-import  <dir>/17.0/bank-statement-import
git clone --depth 1 -b 17.0 https://github.com/OCA/account-reconcile       <dir>/17.0/account-reconcile
cd docs/odoo-lab
ODOO_VERSION=17.0 OCA_DIR=<dir>/17.0 docker compose -p n43lab up -d
python setup_db.py          # database, modules, journal, accounting rights for admin
cd ../.. && sh docs/odoo-lab/push_all.sh
python docs/odoo-lab/readback.py   # lines as stored
docker compose -p n43lab down -v   # (from docs/odoo-lab) and repeat with 18.0
```

The OCA modules are needed only because deduplication uses `unique_import_id`, a field plain Community does not have (the push says so and stops, unless `--no-dedup`). `docs/odoo-lab/` holds the compose file and scripts; the passwords in them are test values for a local, throw-away server.

## Odoo 17

```console
$ c43-to-odoo examples/extracto-casos-raros.c43 --odoo-url http://localhost:18069 --odoo-journal BNK1
999900010000000001 -> journal 'Banco': 4 new, 0 already there, net 107.50
Dry run: nothing written. Add --execute to create the new lines.
[exit 0]
$ c43-to-odoo examples/extracto-casos-raros.c43 --odoo-url http://localhost:18069 --odoo-journal BNK1 --execute
999900010000000001 -> journal 'Banco': 4 new, 0 already there, net 107.50
created 4 lines
[exit 0]
$ c43-to-odoo examples/extracto-casos-raros.c43 --odoo-url http://localhost:18069 --odoo-journal BNK1 --execute
999900010000000001 -> journal 'Banco': 0 new, 4 already there, net 0.00
created 0 lines
[exit 0]
$ c43-to-odoo examples/extracto-ficticio.c43 --odoo-url http://localhost:18069 --odoo-journal BNK1
999900010000000001 -> journal 'Banco': 4 new, 0 already there, net 52.66
Dry run: nothing written. Add --execute to create the new lines.
[exit 0]
$ c43-to-odoo examples/extracto-ficticio.c43 --odoo-url http://localhost:18069 --odoo-journal BNK1 --execute
999900010000000001 -> journal 'Banco': 4 new, 0 already there, net 52.66
created 4 lines
[exit 0]
$ c43-to-odoo examples/extracto-ficticio.c43 --odoo-url http://localhost:18069 --odoo-journal BNK1 --execute
999900010000000001 -> journal 'Banco': 0 new, 4 already there, net 0.00
created 0 lines
[exit 0]
$ c43-to-odoo examples/extracto-usd.c43 --odoo-url http://localhost:18069 --odoo-journal BNK1 --execute
error: currency mismatch: file is USD, journal 'Banco' is EUR
[exit 1]

$ python docs/odoo-lab/readback.py
2026-11-03   -25.00 | CORECOMERCIO EJEMPLO SL RECIBO MENSUAL 0099 SEGUNDA LINEA DEL CONCEPTO MANDATO FICTICIO 000123 | COMERCIO EJEMPLO SL | -
2026-11-03   100.00 | CLIENTE EXTRANJERO LTD | CLIENTE EXTRANJERO LTD | <p>Importe origen 110.00 (divisa 840)</p>
2026-11-03   -25.00 | PROVEEDOR FICTICIO SA RECIBO 0042 | PROVEEDOR FICTICIO SA | -
2026-11-05    -7.50 | INTERESES - COMISIONES - CUSTODIA - GASTOS E IMPUESTOS | - | -
2026-11-05    40.00 | INGRESO EN VENTANILLA | INGRESO EN VENTANILLA | -
2026-11-10   100.00 | CLIENTE DE PRUEBA SL FACTURA 7 | CLIENTE DE PRUEBA SL | -
2026-11-15   -10.00 | INTERESES - COMISIONES - CUSTODIA - GASTOS E IMPUESTOS | - | -
2026-11-20   -12.34 | CORECOMERCIO EJEMPLO SL | COMERCIO EJEMPLO SL | <p>Importe origen 13.50 (divisa 840)</p>
8 lines, net 160.16
```

## Odoo 18

```console
$ c43-to-odoo examples/extracto-casos-raros.c43 --odoo-url http://localhost:18069 --odoo-journal BNK1
999900010000000001 -> journal 'Bank': 4 new, 0 already there, net 107.50
Dry run: nothing written. Add --execute to create the new lines.
[exit 0]
$ c43-to-odoo examples/extracto-casos-raros.c43 --odoo-url http://localhost:18069 --odoo-journal BNK1 --execute
999900010000000001 -> journal 'Bank': 4 new, 0 already there, net 107.50
created 4 lines
[exit 0]
$ c43-to-odoo examples/extracto-casos-raros.c43 --odoo-url http://localhost:18069 --odoo-journal BNK1 --execute
999900010000000001 -> journal 'Bank': 0 new, 4 already there, net 0.00
created 0 lines
[exit 0]
$ c43-to-odoo examples/extracto-ficticio.c43 --odoo-url http://localhost:18069 --odoo-journal BNK1
999900010000000001 -> journal 'Bank': 4 new, 0 already there, net 52.66
Dry run: nothing written. Add --execute to create the new lines.
[exit 0]
$ c43-to-odoo examples/extracto-ficticio.c43 --odoo-url http://localhost:18069 --odoo-journal BNK1 --execute
999900010000000001 -> journal 'Bank': 4 new, 0 already there, net 52.66
created 4 lines
[exit 0]
$ c43-to-odoo examples/extracto-ficticio.c43 --odoo-url http://localhost:18069 --odoo-journal BNK1 --execute
999900010000000001 -> journal 'Bank': 0 new, 4 already there, net 0.00
created 0 lines
[exit 0]
$ c43-to-odoo examples/extracto-usd.c43 --odoo-url http://localhost:18069 --odoo-journal BNK1 --execute
error: currency mismatch: file is USD, journal 'Bank' is EUR
[exit 1]

$ python docs/odoo-lab/readback.py
2026-11-03   -25.00 | CORECOMERCIO EJEMPLO SL RECIBO MENSUAL 0099 SEGUNDA LINEA DEL CONCEPTO MANDATO FICTICIO 000123 | COMERCIO EJEMPLO SL | -
2026-11-03   100.00 | CLIENTE EXTRANJERO LTD | CLIENTE EXTRANJERO LTD | <p>Importe origen 110.00 (divisa 840)</p>
2026-11-03   -25.00 | PROVEEDOR FICTICIO SA RECIBO 0042 | PROVEEDOR FICTICIO SA | -
2026-11-05    -7.50 | INTERESES - COMISIONES - CUSTODIA - GASTOS E IMPUESTOS | - | -
2026-11-05    40.00 | INGRESO EN VENTANILLA | INGRESO EN VENTANILLA | -
2026-11-10   100.00 | CLIENTE DE PRUEBA SL FACTURA 7 | CLIENTE DE PRUEBA SL | -
2026-11-15   -10.00 | INTERESES - COMISIONES - CUSTODIA - GASTOS E IMPUESTOS | - | -
2026-11-20   -12.34 | CORECOMERCIO EJEMPLO SL | COMERCIO EJEMPLO SL | <p>Importe origen 13.50 (divisa 840)</p>
8 lines, net 160.16
```

## What the run taught

- The first `--execute` on Odoo 17 failed for the admin created with the database (`setup_db.py` then granted the group before the Odoo 18 run): Odoo refused `create` on `account.bank.statement.line` because the user lacked `account.group_account_user` (named Show Full Accounting Features in 17). It is a server permission, not a defect of the push; `setup_db.py` grants it and the README now says it. The push shows only the last line of the Odoo error, which here is the generic access message.
- `narration` is stored with Odoo's `<p>` wrapper for the foreign-amount note (record 24); the amount and currency code are intact.
- Partner names are kept as text in `partner_name`; no partner record is created or matched.
- Rare cases covered by `examples/extracto-casos-raros.c43`: two balance blocks of one account merged (1000,00 to 1075,00 to 1107,50), three records 23 joined into one label, record 24 into the note, a movement with no record 23 labelled by its common concept. Covered by `extracto-usd.c43`: a non-EUR file refused.

## Not done

- The CSV route through an Odoo importer was NOT tried. Community 17 and 18 have no CSV statement importer built in; it comes from Enterprise or from OCA `account_statement_import_sheet_file` (needs extra Python libraries in the image). Not attempted in the 15 minute window, so the CSV route stays untested against a real Odoo. This is not a failure of the push.
- `examples/extracto-dos-cuentas.c43` was not pushed: it has two accounts and `--odoo-journal` takes one journal, so it needs two journals matched by IBAN. Covered by unit tests only.
- No real bank file, Odoo 16 or 19, Enterprise, or multi-company database.
