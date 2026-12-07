CREATE EXTENSION IF NOT EXISTS pgcrypto;
CREATE SEQUENCE IF NOT EXISTS member_code_seq START 1;

CREATE TABLE IF NOT EXISTS members (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    firebase_uid VARCHAR(128) UNIQUE NOT NULL,
    member_code VARCHAR(20) UNIQUE NOT NULL DEFAULT ('MITC-2026-' || LPAD(nextval('member_code_seq')::text, 3, '0')),
    student_id VARCHAR(30) UNIQUE NOT NULL,
    full_name VARCHAR(120) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    primary_track VARCHAR(50) NOT NULL,
    skills TEXT[] NOT NULL DEFAULT '{}',
    experience_level VARCHAR(20) NOT NULL DEFAULT 'Beginner',
    open_to_team BOOLEAN NOT NULL DEFAULT FALSE,
    consent_at TIMESTAMPTZ NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE TABLE IF NOT EXISTS events (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(), title VARCHAR(160) NOT NULL, description TEXT NOT NULL,
    event_type VARCHAR(30) NOT NULL, location VARCHAR(120) NOT NULL, event_date TIMESTAMPTZ NOT NULL,
    capacity INT NOT NULL DEFAULT 60 CHECK (capacity > 0), created_by UUID REFERENCES members(id) ON DELETE SET NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE TABLE IF NOT EXISTS event_registrations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(), event_id UUID NOT NULL REFERENCES events(id) ON DELETE CASCADE,
    member_id UUID NOT NULL REFERENCES members(id) ON DELETE CASCADE, checked_in BOOLEAN NOT NULL DEFAULT FALSE,
    checked_in_at TIMESTAMPTZ, registered_at TIMESTAMPTZ NOT NULL DEFAULT NOW(), UNIQUE (event_id, member_id)
);
CREATE INDEX IF NOT EXISTS idx_reg_event ON event_registrations(event_id);
CREATE INDEX IF NOT EXISTS idx_members_directory ON members(open_to_team, primary_track);
