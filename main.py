from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from db.setup import init_db
from ingest import ingest_docs
from graph.pipeline import graph

console = Console()
config = {"configurable": {"thread_id": "session-1"}}
history = []


def main():
    init_db()
    console.print("[bold cyan]Loading embeddings and ingesting docs...[/bold cyan]")
    ingest_docs()
    console.print(Panel("[bold green]Multi-Agent RAG Ready[/bold green]\nType your question or 'exit' to quit.", expand=False))

    while True:
        query = Prompt.ask("\n[bold yellow]You[/bold yellow]")
        if query.lower() == "exit":
            break

        result = graph.invoke(
            {
                "query": query,
                "history": history,
                "route": "",
                "sql_result": None,
                "vector_chunks": None,
                "context": None,
                "answer": ""
            },
            config=config
        )

        answer = result["answer"]
        history.append({"role": "user", "content": query})
        history.append({"role": "assistant", "content": answer})

        console.print(Panel(answer, title="[bold green]Assistant[/bold green]", expand=False))

        if result.get("vector_chunks"):
            sources = set(c["source"] for c in result["vector_chunks"])
            console.print(f"[dim]Sources: {', '.join(sources)}[/dim]")

        console.print(f"[dim]Route: {result.get('route', 'unknown')}[/dim]")


if __name__ == "__main__":
    main()
