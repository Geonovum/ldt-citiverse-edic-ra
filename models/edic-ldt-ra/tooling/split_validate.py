"""Split a generated EDIC layer exchange into an ABB-only definition model (for eGovERA definition
completeness) and keep the full model as the solution model (solution completeness/conformance).
Optionally also produce the egovera:-namespace variant of the definition model for comparison.
Usage: python split_validate.py <exchange.xml>"""
import sys, re, json, collections
import os; sys.path.insert(0, os.environ.get("LDT_ARCHIMATE_MCP", "."))
from pathlib import Path
from lxml import etree
from ldt_archimate_mcp import eira_client
from ldt_archimate_mcp.exchange import validate_xsd
NS = {'a': 'http://www.opengroup.org/xsd/archimate/3.0/'}
src = Path(sys.argv[1]); bundle = src.parent

def load():
    t = etree.parse(str(src)); r = t.getroot()
    defs = {d.get('identifier'): d.findtext('a:name', namespaces=NS) for d in r.iterfind('.//a:propertyDefinition', NS)}
    return t, r, defs

def props(el, defs):
    return {defs[p.get('propertyDefinitionRef')]: p.find('a:value', NS) for p in el.iterfind('a:properties/a:property', NS)}

def definition_only(egovera_ns=False):
    t, r, defs = load()
    sbb = {e.get('identifier') for e in r.iterfind('.//a:elements/a:element', NS)
           if (props(e, defs).get('eira:concept') is not None and props(e, defs)['eira:concept'].text == 'eira:SolutionBuildingBlock')}
    for e in list(r.iterfind('.//a:elements/a:element', NS)):
        if e.get('identifier') in sbb: e.getparent().remove(e)
    rel = set()
    for e in list(r.iterfind('.//a:relationships/a:relationship', NS)):
        if e.get('source') in sbb or e.get('target') in sbb: rel.add(e.get('identifier')); e.getparent().remove(e)
    gone = sbb | rel
    def prune(n):
        for c in list(n):
            if c.get('elementRef') in gone or c.get('relationshipRef') in gone: n.remove(c)
            else: prune(c)
    for v in r.iterfind('.//a:views', NS): prune(v)
    for it in list(r.iter('{%s}item' % NS['a'])):
        if it.get('identifierRef') in gone: it.getparent().remove(it)
    changed = 0
    if egovera_ns:
        for e in r.iterfind('.//a:elements/a:element', NS):
            v = props(e, defs).get('dct:type')
            if v is not None and v.text.startswith('ldt:'): v.text = 'egovera:' + v.text[4:]; changed += 1
    suffix = '_definition_egovera-ns_exchange.xml' if egovera_ns else '_definition_exchange.xml'
    out = bundle / src.name.replace('_exchange.xml', suffix)
    t.write(str(out), xml_declaration=True, encoding='UTF-8')
    return out, len(sbb), len(rel), changed

res = {}
for flag in (False, True):
    out, ns, nr, ch = definition_only(flag)
    v = eira_client.validate(out, 'definition_completeness4.7_0_0', bundle)
    txt = Path(v.report_file).read_text() if v.report_file else ''
    res[out.name] = {"sbbs_removed": ns, "relationships_removed": nr, "dct_type_rewritten": ch,
                     "xsd_valid": validate_xsd(out)['valid'], "result": v.result, "errors": v.errors,
                     "by_rule": dict(collections.Counter(re.findall(r'\[(eGovERA-0\d+)\]', txt))),
                     "upstream_items": sorted(set(re.findall(r"ABB '([^']+)' is not defined in EIRA", txt))),
                     "report": Path(v.report_file).name if v.report_file else None}
(bundle / 'DEFINITION_SPLIT.json').write_text(json.dumps(res, indent=2))
print(json.dumps(res, indent=1))
