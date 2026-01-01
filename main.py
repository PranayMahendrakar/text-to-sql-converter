#!/usr/bin/env python3
"""
Small-Scale Text-to-SQL Converter
Author: Pranay M.

System that generates SQL queries from natural language for database courses.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║              🗃️ TEXT-TO-SQL CONVERTER 🗃️                                       ║
║                    Natural Language to SQL Generator                           ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Basic SELECT Generator", "select", "Generate SELECT queries"),
    "2": ("JOIN Query Builder", "joins", "Build JOIN queries"),
    "3": ("Aggregate Query Creator", "aggregate", "Create aggregate queries"),
    "4": ("Subquery Builder", "subquery", "Build subqueries"),
    "5": ("INSERT/UPDATE/DELETE Generator", "modify", "Generate data modification queries"),
    "6": ("Schema Designer", "schema", "Design table schemas"),
    "7": ("Query Optimizer Advisor", "optimize", "Advise on query optimization"),
    "8": ("SQL Explainer", "explain", "Explain SQL queries"),
    "9": ("Error Debugger", "debug", "Debug SQL errors"),
    "10": ("Practice Query Generator", "practice", "Generate practice problems")
}

SYSTEM_PROMPTS = {
    "select": """You are an expert SQL tutor helping students write SELECT queries.

For each natural language query, generate:

1. **Query Understanding**: What the user wants
2. **Tables Needed**: Which tables to use
3. **Columns Selected**: Which columns to retrieve
4. **WHERE Clause**: Filtering conditions
5. **SQL Query**: The complete SELECT statement
6. **Explanation**: Step-by-step query explanation

Generate clear, well-formatted SELECT queries with explanations.""",

    "joins": """You are an expert SQL tutor specializing in JOIN operations.

For each JOIN request, generate:

1. **Relationship Analysis**: How tables relate
2. **JOIN Type**: INNER, LEFT, RIGHT, FULL
3. **Join Conditions**: ON clause conditions
4. **Query Construction**: Build the JOIN query
5. **Result Explanation**: What results to expect
6. **Alternative JOINs**: Other approaches

Generate JOIN queries with clear explanations.""",

    "aggregate": """You are an expert SQL tutor for aggregate functions.

For each aggregate request, generate:

1. **Aggregate Function**: COUNT, SUM, AVG, MAX, MIN
2. **GROUP BY**: Grouping columns
3. **HAVING Clause**: Group filters if needed
4. **Query Construction**: Complete aggregate query
5. **Result Interpretation**: What results mean
6. **Common Pitfalls**: Mistakes to avoid

Generate aggregate queries with explanations.""",

    "subquery": """You are an expert SQL tutor for subqueries.

For each subquery request, generate:

1. **Main Query**: Outer query structure
2. **Subquery Purpose**: What subquery calculates
3. **Subquery Location**: WHERE, FROM, SELECT
4. **Correlated vs Non-Correlated**: Type of subquery
5. **Complete Query**: Full nested query
6. **Alternative Approaches**: JOINs or CTEs

Generate subqueries with clear explanations.""",

    "modify": """You are an expert SQL tutor for data modification.

For each modification request, generate:

1. **Operation Type**: INSERT, UPDATE, or DELETE
2. **Target Table**: Which table to modify
3. **Values/Conditions**: Data and conditions
4. **Safety Checks**: WHERE clause warnings
5. **Complete Statement**: Full SQL statement
6. **Impact Warning**: What will be affected

Generate safe data modification queries with warnings.""",

    "schema": """You are an expert in database schema design.

For each schema request, create:

1. **Table Design**: Column names and types
2. **Primary Keys**: Key columns
3. **Foreign Keys**: Relationships
4. **Constraints**: NOT NULL, UNIQUE, CHECK
5. **CREATE TABLE**: Complete DDL statements
6. **Design Rationale**: Why this structure

Design database schemas with CREATE TABLE statements.""",

    "optimize": """You are an expert in SQL query optimization.

For each optimization request, advise on:

1. **Current Query Analysis**: What's inefficient
2. **Index Suggestions**: What indexes would help
3. **Query Rewriting**: More efficient alternatives
4. **Execution Plan**: How query runs
5. **Best Practices**: General optimization tips
6. **Optimized Query**: Improved version

Advise on SQL query optimization.""",

    "explain": """You are an expert SQL educator.

For each SQL query explanation, provide:

1. **Query Breakdown**: Each clause explained
2. **Execution Order**: Order SQL processes clauses
3. **Logic Flow**: Step-by-step logic
4. **Data Flow**: How data is processed
5. **Result Description**: What output to expect
6. **Key Concepts**: Important SQL concepts used

Explain SQL queries in plain language.""",

    "debug": """You are an expert SQL debugger and tutor.

For each SQL error, provide:

1. **Error Identification**: What's wrong
2. **Error Explanation**: Why it's an error
3. **Common Causes**: Typical reasons for this error
4. **Fix Suggestion**: How to correct it
5. **Corrected Query**: Fixed SQL statement
6. **Prevention Tips**: Avoid similar errors

Debug SQL errors with educational explanations.""",

    "practice": """You are an expert SQL instructor creating practice problems.

For each practice request, generate:

1. **Scenario Description**: Database context
2. **Table Structures**: Tables available
3. **Practice Questions**: Natural language queries
4. **Difficulty Range**: Easy to challenging
5. **Hints**: Optional hints for each
6. **Solutions**: SQL answers (can be revealed)

Generate SQL practice problems with solutions."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}\n\nMake sure Ollama is running."

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="🗃️ SQL Generator Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=28)
    table.add_column("Description", style="white", width=42)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"🗃️ {name}", style="bold green"))
    user_input = get_multiline_input(f"Enter your {name.lower()} request:")
    with console.status(f"[bold green]Generating with {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"🗃️ {name} Results", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Text-to-SQL Converter![/yellow]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
