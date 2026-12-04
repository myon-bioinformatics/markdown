"""Bootstrap markdown's locked cli_args provider; use its canonical API."""

import importlib.util
import sys
from pathlib import Path

_source = (Path(__file__).resolve().parents[1] / "vendor/cli_args.py").resolve(strict=True)
_name = "markdown_cli_args"
if _name not in sys.modules:
    _spec = importlib.util.spec_from_file_location(_name, _source)
    cli_args = importlib.util.module_from_spec(_spec)
    sys.modules[_name] = cli_args
    try:
        _spec.loader.exec_module(cli_args)
    except BaseException:
        sys.modules.pop(_name, None)
        raise
else:
    cli_args = sys.modules[_name]
if Path(cli_args.__file__).resolve() != _source:
    raise ImportError("markdown cli_args name already bound to another source")
