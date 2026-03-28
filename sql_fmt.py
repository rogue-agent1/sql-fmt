#!/usr/bin/env python3
"""sql_fmt - Format SQL queries with indentation."""
import sys, re

KEYWORDS = ['SELECT','FROM','WHERE','AND','OR','JOIN','LEFT JOIN','RIGHT JOIN','INNER JOIN',
    'OUTER JOIN','ON','GROUP BY','ORDER BY','HAVING','LIMIT','OFFSET','INSERT INTO','VALUES',
    'UPDATE','SET','DELETE FROM','CREATE TABLE','ALTER TABLE','DROP TABLE','UNION','UNION ALL',
    'AS','IN','NOT','BETWEEN','LIKE','IS NULL','IS NOT NULL','EXISTS','CASE','WHEN','THEN','ELSE','END',
    'WITH','DISTINCT','INTO','RETURNING']
NEWLINE_BEFORE = {'SELECT','FROM','WHERE','JOIN','LEFT JOIN','RIGHT JOIN','INNER JOIN',
    'OUTER JOIN','GROUP BY','ORDER BY','HAVING','LIMIT','UNION','UNION ALL','INSERT INTO',
    'UPDATE','SET','DELETE FROM','CREATE TABLE','WITH','RETURNING'}
INDENT_KW = {'AND','OR','ON','WHEN','THEN','ELSE'}

def fmt_sql(sql):
    sql = re.sub(r'\s+', ' ', sql.strip())
    # uppercase keywords
    for kw in sorted(KEYWORDS, key=len, reverse=True):
        sql = re.sub(r'\b' + kw.replace(' ', r'\s+') + r'\b', kw, sql, flags=re.IGNORECASE)
    lines = []
    tokens = re.split(r'(\b(?:' + '|'.join(k.replace(' ',r'\s+') for k in sorted(KEYWORDS,key=len,reverse=True)) + r')\b)', sql)
    for tok in tokens:
        tok = tok.strip()
        if not tok: continue
        if tok in NEWLINE_BEFORE:
            lines.append(tok)
        elif tok in INDENT_KW:
            lines.append('  ' + tok)
        else:
            if lines: lines[-1] = lines[-1] + ' ' + tok
            else: lines.append(tok)
    return '\n'.join(lines)

def main():
    args = sys.argv[1:]
    if '-h' in args: print("Usage: sql_fmt.py [FILE] or pipe SQL"); return
    files = [a for a in args if not a.startswith('-')]
    sql = open(files[0]).read() if files else sys.stdin.read()
    print(fmt_sql(sql))

if __name__ == '__main__': main()
