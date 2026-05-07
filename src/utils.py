from rich.console import Console
from rich.panel import Panel

console = Console()

def print_welcome():
    console.print(Panel.fit("Terminal RAG Chatbot'a Hoş Geldiniz!", style="bold blue"))

def print_user(text):
    console.print(f"[bold green]Siz:[/bold green] {text}")

def print_bot(text):
    console.print(f"[bold cyan]Asistan:[/bold cyan] {text}")

def print_context(source, content):
    console.print(f"[dim]Kaynak: {source}[/dim]")
    console.print(f"[dim]{content[:200]}...[/dim]\n")

def print_info(text):
    console.print(f"[yellow]{text}[/yellow]")

def print_error(text):
    console.print(f"[bold red]Hata:[/bold red] {text}")
