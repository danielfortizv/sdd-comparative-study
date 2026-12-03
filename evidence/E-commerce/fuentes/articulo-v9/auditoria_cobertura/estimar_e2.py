from pathlib import Path
from decimal import Decimal
import re
import json

OUT = Path(__file__).resolve().parents[1]
WORK = OUT.parents[1]
PREV = WORK / 'output/Ecommerce_cobertura_desde_E1_v8/etapas_ecommerce'
LATEX = OUT / 'etapas_ecommerce'
AUDIT = OUT / 'auditoria_cobertura'
TABLE = re.compile(r'\\begin\{table\}\[H\].*?\\end\{table\}', re.S)

def quality_table(stage):
    source = (PREV / f'etapa{stage}.tex').read_text(encoding='utf-8')
    return next(t for t in TABLE.findall(source) if f'tab:ec-coverage-table-e{stage}' in t)

def values(stage):
    result = {}
    for line in quality_table(stage).splitlines():
        parts = [p.strip() for p in line.split('&')]
        if len(parts) == 5 and parts[0] in ['OpenSpec', 'Spec Kit', 'Tessl', 'Kiro']:
            match = re.match(r'([0-9]+,[0-9]+)', parts[4])
            assert match
            result[parts[0]] = Decimal(match.group(1).replace(',', '.'))
    return result

e1, e3 = values(1), values(3)
estimates = {name: (e1[name] + e3[name]) / 2 for name in e1}
note = r'\noindent{\footnotesize\textit{Nota:} Cob. estimada es el promedio aritmético de los porcentajes de E1 y E3 de la misma herramienta: $(\mathrm{Cob}_{E1}+\mathrm{Cob}_{E3})/2$. Es una estimación orientativa para E2, no una medición de pruebas. No se utiliza para verificar cumplimiento ni calcular variaciones de cobertura.}'
table = quality_table(2)
table = table.replace('Volumen, densidad y cobertura -- E-commerce E2', 'Volumen, densidad y cobertura estimada -- E-commerce E2')
table = table.replace(r'\textbf{Cob (\%)}', r'\textbf{Cob. estimada (\%)}')
lines = []
for line in table.splitlines():
    parts = line.split('&')
    if len(parts) == 5 and parts[0].strip() in estimates:
        name = parts[0].strip()
        assert parts[4].strip() == r'N/D \\'
        parts[4] = ' ' + f'{estimates[name]:.2f}'.replace('.', ',') + r' \\'
        line = '&'.join(parts)
    lines.append(line)
table = '\n'.join(lines)
table = table.replace(r'\end{tabularx}\endgroup', r'\end{tabularx}\endgroup' + '\n\\par\\smallskip\n' + note)
source = (PREV / 'etapa2.tex').read_text(encoding='utf-8')
source = source.replace(quality_table(2), table)
old_note = r'En cobertura, N/D significa \emph{sin medición disponible}. Los escaneos preservados de E2 no importaron informes de cobertura de backend ni frontend; su valor automático de 0\% no se publica como una cobertura medida. No se trasladan porcentajes de E1 a código que cambió en E2. BMAD no se desarrolló en esta etapa.'
new_note = r'No se dispone de una medición de cobertura para E2. Los escaneos preservados no importaron informes de backend ni frontend y su 0\% automático no se interpreta como cobertura medida. La tabla presenta un promedio orientativo entre E1 y E3, identificado como estimación. Los distintos alcances de las suites y los cambios de código impiden asegurar que ese promedio se aproxime a la cobertura real de E2. BMAD no se desarrolló en esta etapa.'
assert old_note in source
source = source.replace(old_note, new_note)
(LATEX / 'etapa2.tex').write_text(source, encoding='utf-8')
trace = (PREV / 'cobertura/trazabilidad.tex').read_text(encoding='utf-8')
start = trace.index('En E2 no se recuperaron informes válidos de cobertura.')
trace = trace[:start] + r'''En E2 no se recuperaron informes válidos de cobertura. Los escaneos existentes no configuraron la importación de XML de backend ni de LCOV de frontend; el 0\% registrado en esas condiciones no demuestra que se ejecutaran pruebas con cobertura nula. Para esta etapa se presenta una estimación orientativa, identificada expresamente en la cabecera y en la nota de la tabla:
\[
\widehat{\mathrm{Cob}}_{E2}=\frac{\mathrm{Cob}_{E1}+\mathrm{Cob}_{E3}}{2}.
\]
Este promedio aritmético no constituye un resultado de pruebas ni una estimación estadística validada. Las suites y el código cambian entre etapas, por lo que no puede asegurarse que el valor represente la cobertura real de E2. Se excluye de la evaluación de cumplimiento y del cálculo de variaciones E1--E2 y E2--E3. BMAD únicamente tiene implementación en E1. En E3 y E4 se conservan los porcentajes medidos y su alcance de líneas de producción.
'''
(LATEX / 'cobertura/trazabilidad.tex').write_text(trace, encoding='utf-8')

changes = []
for old in PREV.rglob('*'):
    if old.is_file():
        rel = old.relative_to(PREV)
        if old.read_bytes() != (LATEX / rel).read_bytes(): changes.append(rel.as_posix())
assert set(changes) == {'etapa2.tex', 'cobertura/trazabilidad.tex'}
assert r'\textbf{Cob. estimada (\%)}' in table
assert 'no una medición' in table
assert 'estimación estadística validada' in trace
report = {'resultado': 'OK', 'tipo_de_valores': 'Promedios orientativos, no medidos', 'formula': '(Cobertura E1 + Cobertura E3) / 2', 'estimaciones_E2': {k: {'E1_medida': str(e1[k]), 'E3_medida': str(e3[k]), 'E2_estimada': str(v)} for k,v in estimates.items()}, 'excluidas_de_cumplimiento_y_variaciones': True, 'archivos_modificados': changes, 'resto_de_archivos': 'idénticos a V8'}
(AUDIT / 'estimaciones_e2.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
preview = '\\documentclass{article}\n\\input{styles}\n\\begin{document}\n\\section*{E-commerce E2: cobertura estimada}\n' + table + '\n' + new_note + '\n\\end{document}\n'
(AUDIT / 'vista_previa_estimacion.tex').write_text(preview, encoding='utf-8')
print(json.dumps(report, ensure_ascii=False, indent=2))
