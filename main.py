import questionary
from rich.console import Console
from rich.panel import Panel

console = Console()

from features.transactions.transactions import add_transaction, view_transactions


def handle_transactions():
    """Sub-menu for transaction management."""
    while True:
        console.clear()
        choice = questionary.select(
            "Transaction Management",
            choices=["Add a new transaction", "View all transactions", "Go Back"],
        ).ask()

        if choice == "Add a new transaction":
            add_transaction()
            questionary.text("Press Enter to continue...").ask()
        elif choice == "View all transactions":
            view_transactions()
            questionary.text("Press Enter to continue...").ask()
        elif choice == "Go Back" or choice is None:
            break


def handle_budgets():
    """Placeholder for budget management feature."""
    console.print("[bold cyan]Budget Management[/bold cyan]")
    # Future implementation will go here
    questionary.text("Press Enter to continue...").ask()


def handle_analytics():
    """Placeholder for analytics feature."""
    console.print("[bold cyan]Financial Analytics[/bold cyan]")
    # Future implementation will go here
    questionary.text("Press Enter to continue...").ask()


def main_menu():
    """Displays the main menu and handles user selection."""
    while True:
        console.clear()
        console.print(
            Panel(
                "[bold green]Personal Finance Tracker[/bold green]",
                title="Welcome",
                subtitle="Select an option",
            )
        )
        choice = questionary.select(
            "What would you like to do?",
            choices=[
                "Manage Transactions",
                "Manage Budgets",
                "View Analytics",
                "Exit",
            ],
        ).ask()

        if choice == "Manage Transactions":
            handle_transactions()
        elif choice == "Manage Budgets":
            handle_budgets()
        elif choice == "View Analytics":
            handle_analytics()
        elif choice == "Exit" or choice is None:
            console.print("[bold red]Exiting. Goodbye![/bold red]")
            break


def main():
    try:
        main_menu()
    except KeyboardInterrupt:
        console.print("\n[bold red]Exiting. Goodbye![/bold red]")


if __name__ == "__main__":
    main()
