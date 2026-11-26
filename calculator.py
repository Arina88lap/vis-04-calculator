import operator
import os
import sqlite3
from contextlib import closing
from pathlib import Path

import click


OPERATIONS = {'+': operator.add, '-': operator.sub, '*': operator.mul, '/': operator.truediv}
DB_PATH = Path(os.getenv('HISTORY_DB', '/data/history.sqlite3'))


@click.command()
@click.option('--history', is_flag=True, help='Показать историю вычислений.')
def calculator(history):
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(DB_PATH)) as db, db:
        db.execute('CREATE TABLE IF NOT EXISTS history (id INTEGER PRIMARY KEY, expression TEXT NOT NULL)')
        if history:
            for (expression,) in db.execute('SELECT expression FROM history ORDER BY id'):
                click.echo(expression)
            return

        first = click.prompt('Первое число', type=float)
        symbol = click.prompt('Операция', type=click.Choice(list(OPERATIONS)))
        second = click.prompt('Второе число', type=float)
        if symbol == '/' and second == 0:
            raise click.ClickException('Деление на ноль.')

        result = OPERATIONS[symbol](first, second)
        expression = f'{first:g} {symbol} {second:g} = {result:g}'
        db.execute('INSERT INTO history (expression) VALUES (?)', (expression,))
        click.echo(expression)


if __name__ == '__main__':
    calculator()
