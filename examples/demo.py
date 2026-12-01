from pathlib import Path
from zipfile import ZipFile
from io import BytesIO

from src.agents import ComplianceAgent
from src.document_loader import load_local_path
from src.frameworks import get_controls
from src.reporting import build_audit_zip


def main():
    document = load_local_path(Path(__file__).with_name("synthetic_access_policy.txt"))
    agent = ComplianceAgent([document], use_ai=False)
    framework = "SOC 2 Readiness"
    assert get_controls([framework]), "Unknown demo framework"
    result = agent.analyze([framework])
    for mapping in result.control_mappings:
        for evidence in mapping.evidence[:1]:
            print(mapping.control_id, mapping.status, evidence["source_title"], evidence["evidence_id"])
    with ZipFile(BytesIO(build_audit_zip(result))) as archive:
        print("Audit files:", ", ".join(archive.namelist()))


if __name__ == "__main__":
    main()
