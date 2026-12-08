"""SEO/AEO helpers shared by the HTML and Markdown renderers."""

from typing import Any, Dict, List, Optional

from .utils import parse_timestamp, utc_display

META_DESCRIPTION_MAX = 160


def build_page_summary(widget_results: List[tuple]) -> Optional[Dict[str, Any]]:
    """Collect summary facts from widgets.

    Args:
        widget_results: List of (widget, processed_data) tuples

    Returns:
        {"facts": [...], "as_of_iso": str, "as_of_display": str} or None if no widget
        provides facts. "as_of" is the most recent fetch time among contributing widgets.
    """
    facts = []
    latest = None
    for widget, processed_data in widget_results:
        try:
            widget_facts = widget.get_summary_facts(processed_data)
        except Exception as e:
            print(f"    ⚠️  Summary facts failed for {widget.widget_type}: {e}")
            continue
        if not widget_facts:
            continue
        facts.extend(widget_facts)
        fetched_at = parse_timestamp(processed_data.get("fetched_at"))
        if fetched_at and (latest is None or fetched_at > latest):
            latest = fetched_at

    if not facts:
        return None

    return {
        "facts": facts,
        "text": ". ".join(facts) + ".",
        "as_of_iso": latest.isoformat(timespec='seconds') if latest else None,
        "as_of_display": utc_display(latest) if latest else None,
    }


def page_base_description(page_config) -> str:
    """Static description for a page: seo_description, falling back to description."""
    return page_config.seo_description or page_config.description or ""


def build_meta_description(page_config, summary: Optional[Dict[str, Any]]) -> str:
    """Meta description: as many whole summary facts as fit, then the static description."""
    base = page_base_description(page_config)
    if not summary:
        return base

    parts = []
    length = 0
    for fact in summary["facts"]:
        sentence = fact + "."
        added = len(sentence) + (1 if parts else 0)
        if length + added > META_DESCRIPTION_MAX:
            break
        parts.append(sentence)
        length += added

    if base and length + len(base) + 1 <= META_DESCRIPTION_MAX:
        parts.append(base)

    return " ".join(parts) if parts else base


def page_title(page_config, project_name: str) -> str:
    """<title> for a page: seo_title, falling back to "{name} - {project}"."""
    return page_config.seo_title or f"{page_config.name} - {project_name}"


def organization_schema(project_name: str, base_url: str, github_url: Optional[str]) -> Dict[str, Any]:
    """schema.org Organization for the site publisher."""
    org = {
        "@type": "Organization",
        "@id": f"{base_url}/#organization",
        "name": project_name,
        "url": f"{base_url}/",
    }
    if github_url:
        org["sameAs"] = [github_url]
    return org


def website_schema(project_name: str, base_url: str, description: str) -> Dict[str, Any]:
    """schema.org WebSite for the whole deployment."""
    return {
        "@type": "WebSite",
        "@id": f"{base_url}/#website",
        "name": project_name,
        "url": f"{base_url}/",
        "description": description,
        "publisher": {"@id": f"{base_url}/#organization"},
    }
