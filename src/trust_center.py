from __future__ import annotations

import streamlit as st


def public_demo_documents() -> dict[str, str]:
    """Return fixed synthetic previews, independent of uploaded evidence."""
    return {
        "sample_control_evidence.txt": (
            "Fictional access-control evidence for a local demonstration. "
            "Example reviewers check access quarterly."
        ),
        "sample_security_summary.txt": (
            "Fictional security review template. No assessment has been performed."
        ),
    }


def render_trust_center() -> None:
    st.markdown("## Trust centre demonstration")
    st.caption("The access workflow and downloadable examples use fictional material.")

    if st.checkbox("Preview the sample document access workflow"):
        for filename, content in public_demo_documents().items():
            st.download_button(filename, data=content, file_name=filename, mime="text/plain")
