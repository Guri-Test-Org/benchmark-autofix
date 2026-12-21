"""Accepted event formats for trace_rollup ingestion."""

SUPPORTED = ('json', 'csv')


def accepts(fmt: str) -> bool:
    """Match a normalized format against the supported codecs."""
    return fmt.strip().lower() in SUPPORTED
