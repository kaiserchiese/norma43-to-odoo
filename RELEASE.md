# Release to PyPI

The package name `norma43-to-odoo` was free on PyPI on 2026-12-09 (`https://pypi.org/pypi/norma43-to-odoo/json` answered 404). The command and the import package keep their names: `c43-to-odoo` and `c43_to_odoo`.

```console
python -m pip install build twine
python -m build
python -m twine check dist/*
python -m twine upload dist/*
```

`twine upload` asks for a PyPI API token (user `__token__`). Create the account and the token on pypi.org first.
To rehearse without publishing, upload to TestPyPI: `python -m twine upload --repository testpypi dist/*`.
After the upload: `pip install norma43-to-odoo` in a clean virtualenv, then `c43-to-odoo --help`.
For the next release, raise `version` in `pyproject.toml`, tag `vX.Y.Z`.
