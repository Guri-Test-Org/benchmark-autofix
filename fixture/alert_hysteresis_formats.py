"""Accepted event formats for alert_hysteresis ingestion."""

SUPPORTED = ('json', 'csv')


def accepts(fmt: str) -> bool:
    """Match a normalized format against the supported codecs."""
    return fmt.strip().lower() in SUPPORTED
