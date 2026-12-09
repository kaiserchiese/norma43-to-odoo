#!/bin/sh
# Run from the repository root with the Odoo from docker-compose.yml up and setup_db.py done.
export ODOO_DB=n43test ODOO_USER=admin ODOO_API_KEY=admin PYTHONPATH="$(pwd)/src" PYTHONUTF8=1
U=http://localhost:18069
run() { echo "\$ c43-to-odoo $*"; python -c "import sys;from c43_to_odoo.cli import main;sys.exit(main(sys.argv[1:]))" "$@"; echo "[exit $?]"; }
for f in casos-raros ficticio; do
  run examples/extracto-$f.c43 --odoo-url $U --odoo-journal BNK1
  run examples/extracto-$f.c43 --odoo-url $U --odoo-journal BNK1 --execute
  run examples/extracto-$f.c43 --odoo-url $U --odoo-journal BNK1 --execute   # again: all duplicates
done
run examples/extracto-usd.c43 --odoo-url $U --odoo-journal BNK1 --execute    # USD file, EUR journal: refused
