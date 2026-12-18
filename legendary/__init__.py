"""Legendary!"""

import os
import re
from importlib.metadata import PackageNotFoundError, version


def _source_version():
    # Run from a source checkout without installing: take the version from pyproject.toml
    pyproject = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'pyproject.toml'
    )
    try:
        with open(pyproject, encoding='utf-8') as f:
            match = re.search(r'^version\s*=\s*"([^"]+)"', f.read(), re.MULTILINE)
    except OSError:
        match = None
    return match.group(1) if match else '0.0.0'


try:
    __version__ = version('legendary-gl')
except PackageNotFoundError:
    __version__ = _source_version()
__codename__ = 'Lowlife'
