-- Extension pgvector
CREATE EXTENSION IF NOT EXISTS vector;

-- Schémas applicatifs (vides, remplis plus tard par LangGraph)
CREATE SCHEMA IF NOT EXISTS checkpoints;
CREATE SCHEMA IF NOT EXISTS store;
CREATE SCHEMA IF NOT EXISTS interaction_log;
