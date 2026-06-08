"""Adapter loader for job portal adapters.

Simple dynamic loader: adapters are expected under `src.adapters` package
and expose a class named `<PortalName>Adapter` or `Adapter`.
"""
from importlib import import_module


def load_adapter(name: str, **kwargs):
    """Load an adapter module by name (e.g., 'emploi_quebec') and return an instance.

    Usage:
        adapter = load_adapter('emploi_quebec', no_network=True)
    """
    module_path = f"src.adapters.{name}"
    mod = import_module(module_path)
    # find first class whose name ends with 'Adapter'
    for cname in dir(mod):
        if cname.lower().endswith('adapter'):
            cls = getattr(mod, cname)
            try:
                return cls(**kwargs)
            except TypeError:
                return cls()
    raise RuntimeError(f"No adapter class found in module {module_path}")
