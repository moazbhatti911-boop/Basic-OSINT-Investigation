try:
    from rich.console import Console
    console = Console()
except ImportError:
    import sys
    console = None


def info(msg):
    console.print(f"[cyan][*][/cyan] {msg}")


def success(msg):
    console.print(f"[green][+][/green] {msg}")


def warning(msg):
    console.print(f"[yellow][!][/yellow] {msg}")


def error(msg):
    console.print(f"[red][-][/red] {msg}")