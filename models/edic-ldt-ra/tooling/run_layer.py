"""Generate a standalone EDIC LDT RA layer from a catalogue, emit Exchange Format, run the XSD gate,
the local LDT rules (Python + Schematron) and the EC ITB EIRA/eGovERA validators. Archives everything
in a bundle directory. Usage:
  python run_layer.py <catalogue.csv> <bundle_name> <model_title> [types,comma,separated]
"""
import json
import shutil
import sys
import time
from pathlib import Path

import os
REPO = Path(os.environ.get("LDT_ARCHIMATE_MCP", "."))  # path to a clone of gitlab.com/ilabs-technologies/ldt-archimate-mcp
sys.path.insert(0, str(REPO))

from ldt_archimate_mcp import edic, eira_client, rules, server  # noqa: E402
from ldt_archimate_mcp.exchange import emit_exchange, validate_xsd  # noqa: E402

PURI_BASE = "https://ilabs.ai/id/edic-ldt/abb/"

catalogue, bundle_name, title = sys.argv[1], sys.argv[2], sys.argv[3]
types = sys.argv[4].split(",") if len(sys.argv) > 4 else [
    "solution_completeness_basic.7_0_0", "solution_conformance4.7_0_0"]  # definition: split_validate.py

# point the generator at the chosen catalogue
edic.CATALOGUE = Path(catalogue)
_orig_load = edic.load_catalogue
edic.load_catalogue = lambda path=None: _orig_load(Path(catalogue))

out = REPO / "out"
bundle = out / bundle_name
bundle.mkdir(parents=True, exist_ok=True)
name = bundle_name + ".archimate"

eg = server._model("egovera")
target = edic.empty_model(title)
rep = edic.EdicGenerator(target, eg, puri_base=PURI_BASE, set_model_type=True).run()
# Fix A (10 Dec 2026): eGovERA-006 expects dct:type in the egovera: namespace for ABBs defined in an
# eGovERA-based model; the generator writes ldt:. Rewrite the value only (property names untouched).
import os
DCT_FIX = 0
if os.environ.get("DCT_FIX", "1") == "1":
    for prop in target.root.iter("property"):
        if prop.get("key") == "dct:type" and (prop.get("value") or "").startswith("ldt:"):
            prop.set("value", "egovera:" + prop.get("value")[4:]); DCT_FIX += 1
    target._index()
# Fix B (10 Dec 2026): the ITB's reference model does not know eGovERA capabilities nor the 2026 EIRA
# 'Trusted Issuers Registry'; three ABBs now specialise EIRA-core parents. The precise eGovERA/EIRA concept
# is kept as skos:closeMatch so the lineage is not lost.
CLOSE = {"Local Digital Twin Capability": "http://data.europa.eu/dr8/egovera/DigitalTwinCapability",
         "Twin Data Management Capability": "http://data.europa.eu/dr8/egovera/DataManagementCapability",
         "Trusted Issuers Registry (Twin)": "http://data.europa.eu/dr8/TrustedIssuersRegistryApplicationComponent"}
for c in list(target.elements.values()):
    if c.name in CLOSE and c.properties.get("eira:specialises") != CLOSE[c.name]:
        target.set_property(c, "skos:closeMatch", CLOSE[c.name])
model_path = target.save(bundle / name)
server._models["edic"] = target

xml_path, em = emit_exchange(target, bundle / name.replace(".archimate", "_exchange.xml"))
xsd = validate_xsd(xml_path)

results = []
if xsd["valid"]:
    r1 = rules.run_and_archive(target, bundle, eg, puri_base=PURI_BASE, stem=Path(name).stem)
    results.append({"type": r1.validation_type, "engine": "local", "result": r1.result, "errors": r1.errors,
                    "warnings": r1.warnings, "report": r1.report_file})
    r2 = rules.run_schematron(xml_path, bundle)
    results.append({"type": r2.validation_type, "engine": "local-schematron", "result": r2.result, "errors": r2.errors,
                    "warnings": r2.warnings, "report": r2.report_file})
    for t in types:
        res = eira_client.validate(xml_path, t, bundle)
        s = res.summary()
        results.append({"type": t, "engine": "itb", "result": res.result, "errors": res.errors, "warnings": res.warnings,
                        "report": res.report_file, "fault": res.fault,
                        "first_items": [ {k: i.get(k) for k in ("type", "description", "location")} for i in s["items"][:60]]})

summary = {"dct_type_fix": DCT_FIX, "stamp": time.strftime("%Y%m%dT%H%M%SZ", time.gmtime()), "catalogue": catalogue, "puri_base": PURI_BASE,
           "generated": rep.as_dict(), "stats": {k: v for k, v in target.stats().items() if ":" not in k},
           "xsd": xsd, "skipped": em.skipped[:20], "validations": results, "endpoint": eira_client.ENDPOINT}
(bundle / "SUMMARY.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False, default=str))
print(json.dumps({"bundle": str(bundle), "stats": summary["stats"], "xsd": xsd,
                  "validations": [{k: v for k, v in r.items() if k != "first_items"} for r in results]},
                 indent=1, default=str))
