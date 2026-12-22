def ready(owner, versioned, embedded, fresh_days):
    return bool(owner) and versioned and embedded and fresh_days<=90
