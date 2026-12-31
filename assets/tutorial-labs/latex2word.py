# Teaching calculation only; not a package implementation.
from math import sqrt, exp, log, ceil, floor, acos, atan2, pi

def calculate(equations, editable, tables, native_tables):
    equation_preservation = min(editable,equations)/equations
    table_preservation = min(native_tables,tables)/tables
    combined = (min(editable,equations)+min(native_tables,tables))/(equations+tables)
    return {'equation_preservation': equation_preservation, 'table_preservation': table_preservation, 'combined': combined}

if __name__ == '__main__':
    values = {'equations': 20, 'editable': 17, 'tables': 10, 'native_tables': 8}
    for name, value in calculate(**values).items():
        print(f'{name}: {value:.10g}')
