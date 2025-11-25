import questionary
from rich.console import Console
from datetime import datetime

console = Console()

EXPENSE_CATEGORIES = ["Food", "Transport", "Shopping", "Bills", "Entertainment", "Health", "Other"]
INCOME_CATEGORIES = ["Salary", "Freelance", "Business", "Investment", "Gift", "Other"]
TRANSACTIONS_FILE = "database/transactions.txt"

def add_transaction():
    """Adds a new transaction (income or expense) to the transactions file."""
    
    transaction_type = questionary.select(
        "What type of transaction is this?",
        choices=["Expense", "Income"]
    ).ask()

    if not transaction_type:
        return

    amount_str = questionary.text("Enter the amount:").ask()
    if not amount_str:
        return
        
    try:
        amount_paisa = int(float(amount_str) * 100)
    except ValueError:
        console.print("[bold red]Invalid amount. Please enter a number.[/bold red]")
        return

    if transaction_type == "Expense":
        category = questionary.select(
            "Select an expense category:",
            choices=EXPENSE_CATEGORIES
        ).ask()
    else: # Income
        category = questionary.select(
            "Select an income category:",
            choices=INCOME_CATEGORIES
        ).ask()
        
    if not category:
        return

    description = questionary.text("Enter a description:").ask()
    if not description:
        description = ""

    date = datetime.now().strftime("%Y-%m-%d")

    try:
        with open(TRANSACTIONS_FILE, "a") as f:
            f.write(f"{date},{transaction_type},{category},{amount_paisa},{description}\n")
        console.print("[bold green]Transaction added successfully![/bold green]")
    except IOError as e:
        console.print(f"[bold red]Error writing to transactions file: {e}[/bold red]")

def view_transactions():
    """Displays all transactions in a table."""
    try:
        with open(TRANSACTIONS_FILE, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        console.print("[bold red]No transactions found.[/bold red]")
        return

    from rich.table import Table

    table = Table(title="All Transactions")
    table.add_column("Date", style="cyan")
    table.add_column("Type", style="magenta")
    table.add_column("Category", style="green")
    table.add_column("Amount", justify="right", style="yellow")
    table.add_column("Description", style="white")

    for line in lines:
        date, trans_type, category, amount_paisa, description = line.strip().split(",", 4)
        amount = f"{int(amount_paisa) / 100:.2f}"
        table.add_row(date, trans_type, category, amount, description)

    console.print(table)


if __name__ == '__main__':
    add_transaction()
