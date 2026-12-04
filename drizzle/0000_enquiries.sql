CREATE TABLE enquiries (
    id TEXT PRIMARY KEY NOT NULL,
    received_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    phone TEXT NOT NULL,
    postcode TEXT NOT NULL,
    service TEXT NOT NULL,
    details TEXT NOT NULL
);
