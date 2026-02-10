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
def ingest(source: str):
    """
    Ingest a file or URL into the twin's knowledge base.
    """
    import asyncio
    from ai_digital_twin.services.ingestion import IngestionEngine
    # Note: Mocking knowledge service for CLI demo
    engine = IngestionEngine(None) 
    
    if source.startswith("http"):
        asyncio.run(engine.ingest_url(source))
    else:
        asyncio.run(engine.ingest_file(source))
    
    console.print(f"[green]✔[/green] Successfully ingested: {source}")

@app.command()
def deploy(target: str = "docker-compose"):
    """
    Generate deployment configurations (docker-compose, k8s).
    """
    from ai_digital_twin.core.deploy.scaffolder import generate_deployment_config
    
    filename = "docker-compose.yaml" if target == "docker-compose" else "deployment.yaml"
    path = generate_deployment_config(target, filename)
    
    console.print(f"[green]✔[/green] Generated {target} config at [bold]{path}[/bold]")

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
