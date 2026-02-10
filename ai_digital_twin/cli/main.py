import typer
import os
import yaml
from pathlib import Path
from rich.console import Console
from rich.panel import Panel

app = typer.Typer(help="AI Digital Twin Framework CLI")
console = Console()

@app.command()
def init(path: str = "."):
    """
    Initialize a new AI Digital Twin project structure.
    """
    base_path = Path(path)
    dirs = [
        "config/agents",
        "config/policies",
        "ai_digital_twin/core",
        "ai_digital_twin/services",
        "logs"
    ]
    
    for d in dirs:
        (base_path / d).mkdir(parents=True, exist_ok=True)
        console.print(f"[green]✔[/green] Created {d}")
    
    console.print(Panel("AI Digital Twin project initialized successfully!", title="Success", style="bold green"))

@app.command()
def create_agent(name: str):
    """
    Create a new agent configuration from a template.
    """
    agent_dir = Path("config/agents")
    agent_dir.mkdir(parents=True, exist_ok=True)
    
    config = {
        "name": name,
        "persona": "Define your persona here...",
        "tools": [],
        "policies": ["standard-safety"]
    }
    
    file_path = agent_dir / f"{name}.yaml"
    with open(file_path, "w") as f:
        yaml.dump(config, f)
    
    console.print(f"[green]✔[/green] Agent '{name}' config created at {file_path}")

@app.command()
def verify():
    """
    Run the framework integration tests.
    """
    import asyncio
    from tests.verify_integration import verify_system
    
    console.print("[cyan]Running system verification...[/cyan]")
    asyncio.run(verify_system())

if __name__ == "__main__":
    app()
