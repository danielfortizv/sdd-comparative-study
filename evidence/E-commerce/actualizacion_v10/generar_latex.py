"""Generate article inputs from the same canonical data used by the eight XLSX files.

Standard library only. Run from any directory. Does not edit article source files.
"""
from pathlib import Path
from decimal import Decimal,ROUND_HALF_UP
import json,hashlib,csv

BASE=Path(__file__).resolve().parent
SOURCE=BASE/'metricas_canonicas_v10.json'
OUT=BASE/'latex_generado'
TOOLS=['OpenSpec','Spec Kit','Tessl','BMAD Method','Kiro']
SLUG={'OpenSpec':'openspec','Spec Kit':'speckit','Tessl':'tessl','BMAD Method':'bmad','Kiro':'kiro'}
DISPLAY={'BMAD Method':'BMAD'}
def number(value,digits=0,local=False):
    if value is None:return 'N/D'
    if isinstance(value,str):return value
    q=Decimal(str(value)).quantize(Decimal(10)**-digits,rounding=ROUND_HALF_UP)
    s=f'{q:.{digits}f}'
    if local:
        whole,_,fraction=s.partition('.')
        whole=f'{int(whole):,}'.replace(',','.')
        return whole+('{,}'+fraction if digits else '')
    return s
def table(caption,label,headers,rows):
    # Use the article's existing booktabs/tabularx/Y style, without new packages.
    columns='l '+' '.join('Y' for _ in headers[1:])
    return '\n'.join([r'\begin{table}[H]',r'\centering',r'\caption{'+caption+'}',r'\label{'+label+'}',r'\begingroup\footnotesize\setlength{\tabcolsep}{3pt}',r'\begin{tabularx}{\textwidth}{'+columns+'}',r'\toprule',' & '.join(r'\textbf{'+x+'}' for x in headers)+r' \\',r'\midrule',*[' & '.join(row)+r' \\' for row in rows],r'\bottomrule',r'\end{tabularx}\endgroup',r'\end{table}',''])
def generate():
    d=json.loads(SOURCE.read_text(encoding='ascii'));OUT.mkdir(exist_ok=True)
    source_hash=hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    macros=['% Generated from metricas_canonicas_v10.json; do not edit numeric literals.',f'% SHA256 {source_hash}',r'\providecommand{\ECValue}[3]{\csname ECraw#1#2#3\endcsname}',r'\providecommand{\ECDisplay}[3]{\csname ECfmt#1#2#3\endcsname}']
    csvrows=[]
    for r in d['rows']:
        stage=r['stage'];slug=SLUG[r['tool']]
        fields={'req-f':(r.get('functional_requirements'),0),'req-nf':(r.get('nonfunctional_requirements'),0),'req-total':(r.get('requirements'),0),'req-clod':(r.get('req_clod'),3),'spec-files':(r.get('spec_files'),0),'spec-lines':(r.get('spec_lines'),0),'density':(r.get('spec_density'),2),'code-spec':(r.get('ratio_ce'),3),'loc':(r.get('loc'),0),'loc-added':(r.get('added_loc'),0),'loc-deleted':(r.get('deleted_loc'),0),'credits':('N/A' if r.get('credits_status')=='not_applicable' else r.get('credits'),2)}
        for name,(value,digits) in fields.items():
            if r['status']=='not-executed':value='NE'
            raw=number(value,digits);fmt=number(value,digits,True)
            macros.extend([r'\expandafter\def\csname ECraw'+str(stage)+slug+name+r'\endcsname{'+raw+'}',r'\expandafter\def\csname ECfmt'+str(stage)+slug+name+r'\endcsname{'+fmt+'}'])
            csvrows.append({'stage':stage,'tool':r['tool'],'metric':name,'value':value,'digits':digits,'latex_macro':f'\\ECDisplay{{{stage}}}{{{slug}}}{{{name}}}'})
        for j,key in enumerate(['min','q1','median','q3','max']):
            value='NE' if r['status']=='not-executed' else r['distribution'][j]
            macros.extend([r'\expandafter\def\csname ECraw'+str(stage)+slug+key+r'\endcsname{'+number(value,2)+'}',r'\expandafter\def\csname ECfmt'+str(stage)+slug+key+r'\endcsname{'+number(value,1,True)+'}'])
    (OUT/'metricas-v10.tex').write_text('\n'.join(macros)+'\n',encoding='utf-8')
    trends=[]
    for stage in range(1,5):
        sr=[next(r for r in d['rows'] if r['stage']==stage and r['tool']==t) for t in TOOLS]
        def cell(r,key):return f'\\ECDisplay{{{stage}}}{{{SLUG[r["tool"]]}}}{{{key}}}'
        crows=[[DISPLAY.get(r['tool'],r['tool']),*[cell(r,k) for k in ['spec-files','spec-lines','density','code-spec','req-total','req-clod']]] for r in sr]
        c=table(f'Especificaciones nativas retenidas -- E-commerce E{stage} (recuento V10)',f'tab:ec-spec-v10-e{stage}',['Herramienta','Archs .md','Lín. Spec','Densidad','Ratio C/E',r'\# Req','Req/CLOD'],crows)
        (OUT/f'especificaciones-e{stage}.tex').write_text(c,encoding='utf-8')
        split=table(f'Desglose de requisitos revisados -- E-commerce E{stage}',f'tab:ec-reqsplit-v10-e{stage}',['Herramienta','Funcionales','No funcionales','Total'],[[DISPLAY.get(r['tool'],r['tool']),*[cell(r,k) for k in ['req-f','req-nf','req-total']]] for r in sr])
        (OUT/f'desglose-requisitos-e{stage}.tex').write_text(split,encoding='utf-8')
        stats=table(f'Cinco números de líneas por archivo -- E-commerce E{stage}',f'tab:ec-five-v10-e{stage}',['Herramienta','Mínimo','Q1','Mediana','Q3','Máximo'],[[DISPLAY.get(r['tool'],r['tool']),*[cell(r,k) for k in ['min','q1','median','q3','max']]] for r in sr])
        (OUT/f'distribucion-e{stage}.tex').write_text(stats,encoding='utf-8')
        if stage>1:
            loc=table(f'Evolución del volumen de código -- E-commerce E{stage}',f'tab:ec-loc-v10-e{stage}',['Herramienta','LOC Sonar',r'LOC añadidas$^{*}$',r'LOC eliminadas$^{*}$'],[[DISPLAY.get(r['tool'],r['tool']),*[cell(r,k) for k in ['loc','loc-added','loc-deleted']]] for r in sr])
            loc+=r'{\footnotesize $^{*}$Diferencias léxicas de producción frente al snapshot inicial heredado verificado. Excluyen líneas vacías, comentarios y docstrings. No equivalen a métricas NCLOC/new\_code de SonarQube ni necesariamente a su diferencia neta.}'+'\n'
            (OUT/f'loc-e{stage}.tex').write_text(loc,encoding='utf-8')
        pts=[]
        for r in sr:
            if r['status']=='not-executed':continue
            slug=SLUG[r['tool']]
            pts.append({'tool':r['tool'],'x_loc':r['loc'],'x_requirements':r['requirements'],'y_spec_lines':r['spec_lines'],'document_lines':[v['lines'] for v in r['spec_inventory']]})
        (OUT/f'datos-graficas-e{stage}.json').write_text(json.dumps(pts,ensure_ascii=True,indent=2),encoding='ascii')
        for metric in ['x_loc','x_requirements']:
            xs=[p[metric] for p in pts];ys=[p['y_spec_lines'] for p in pts];mx=sum(xs)/len(xs);my=sum(ys)/len(ys)
            sxx=sum((v-mx)**2 for v in xs);sxy=sum((x-mx)*(y-my) for x,y in zip(xs,ys))
            slope=sxy/sxx;intercept=my-slope*mx
            trends.append({'stage':stage,'x':metric,'y':'spec_lines','n':len(xs),'slope':slope,'intercept':intercept,'line_endpoints':[[min(xs),slope*min(xs)+intercept],[max(xs),slope*max(xs)+intercept]],'interpretation':'Descriptive least-squares line only; no causal or inferential claim.'})
    (OUT/'tendencias_v10.json').write_text(json.dumps(trends,ensure_ascii=True,indent=2),encoding='ascii')
    with (OUT/'sustituciones_celdas.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=csvrows[0].keys());w.writeheader();w.writerows(csvrows)
    (OUT/'metodologia-v10.tex').write_text(r'''\paragraph{Recuento documental revisado (V10).}
El recuento utiliza obligaciones normativas verificables de los documentos nativos de requisitos y criterios de aceptación, con trazabilidad por archivo, línea y cita. Se separan acciones independientes; los padres con hijos explícitos se sustituyen por esos hijos. No se vuelven a contar escenarios ilustrativos, duplicados identificados ni enmiendas sustituidas. Un conjunto de campos de una misma respuesta se trata como un criterio de completitud salvo que el documento lo descomponga en hijos explícitos. Se incluyen restricciones de alcance formuladas como obligaciones y se excluyen tareas, ejemplos y supuestos meramente explicativos. F identifica comportamiento observable de negocio/aplicación; NF identifica restricciones de seguridad, accesibilidad/usabilidad, arquitectura, confiabilidad/rendimiento, verificación/despliegue, idioma y alcance. Es una clasificación documental analítica, no una medición de cumplimiento ni una puntuación de calidad. Se ha aplicado a E1--E4; los totales históricos heterogéneos de E1 se conservan como procedencia, pero no se mezclan con la serie revisada. Req/CLOD se recalcula como total revisado dividido entre líneas no vacías, por 100.

\paragraph{Volumen documental histórico de OpenSpec E1.}
Las primeras respuestas \texttt{read\_file} de la sesión de implementación inicial permiten recuperar los cuatro documentos anteriores a las correcciones posteriores: propuesta 15, diseño 40, tareas 28 y especificación 117 líneas no vacías, que suman la línea base histórica de 200. Se preservan las respuestas, sus identificadores y el hash de la sesión. El árbol posterior de 205 líneas no se utiliza para sustituir ese snapshot. Los cuartiles se calculan mediante interpolación lineal: mínimo 15, Q1 24,75, mediana 34, Q3 59,25 y máximo 117.

\paragraph{Altas y bajas de código.}
Las diferencias se calculan entre el snapshot realmente heredado al inicio y el árbol final de cada etapa, verificando los hashes de origen. Se usa el alcance activo de producción, excluyendo pruebas, dependencias y monolitos obsoletos. La tokenización Pygments elimina comentarios y docstrings y se descartan líneas vacías; se comparan las líneas restantes recortadas con SequenceMatcher, sin heurística de renombres. Son altas/bajas léxicas, distintas de NCLOC y new\_code de SonarQube. E2 hereda algunas correcciones documentadas de E1 y no debe presentarse como una comparación directa con la primera implementación congelada.

\paragraph{Disponibilidad de consumo.}
Los créditos nativos de Kiro no aplican a las herramientas que usan Gemini y se marcan N/A. Se mantienen N/D para los tokens de Kiro, sus llamadas a herramientas de E1 y el tiempo de procesamiento CLI de E3--E4, que no se exponen en la evidencia conservada. No se convierten créditos a tokens ni intervalos de reloj a procesamiento. La cobertura de E2 continúa siendo el promedio orientativo explícitamente estimado de V9, excluido del cumplimiento y las variaciones de cobertura.
''',encoding='utf-8')
    print('Generated LaTeX macros, 15 table fragments, graph data and methodology from SHA256',source_hash)
if __name__=='__main__':generate()
