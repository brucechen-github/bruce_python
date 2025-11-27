"""
执行
python Registry_Pattern\main.py text reverse "123 sdf"
python Registry_Pattern\main.py text count "123 sdf"
"""


import importlib
import pkgutil

import typer

from cmd_example.registry import get_registry

app = typer.Typer()


def load_text_commands():
    import cmd_example.commands.text
    for _,module_name,_ in pkgutil.iter_modules(cmd_example.commands.text.__path__):
        importlib.import_module(f'cmd_example.commands.text.{module_name}')

def register_with_types():
    group_apps:dict[str, typer.Typer]={}
    for group,name,func in get_registry():
        if group not in group_apps:
            group_apps[group]=typer.Typer()
            app.add_typer(group_apps[group], name=group)
        group_apps[group].command(name)(func)

if __name__ == '__main__':
    load_text_commands()
    register_with_types()
    app()