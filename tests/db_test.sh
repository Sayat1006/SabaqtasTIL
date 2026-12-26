#!/bin/bash
# Дерекқордың миграцияларын бос жергілікті Postgres-те сынау: bash tests/db_test.sh (postgres ретінде қосыла алатын psql керек)
# Supabase-тің өз бөліктері (auth, realtime, pg_net, pg_cron) орнына жеңіл жалған нұсқа қойылады.
set -e; cd "$(dirname "$0")/.."; DB=til_test; export PGOPTIONS='-c client_min_messages=warning'
psql -qX -d postgres -c "drop database if exists $DB" -c "create database $DB"
P="psql -qX -v ON_ERROR_STOP=1 -d $DB"
$P -f tests/db_stub.sql
for f in supabase/migrations/*.sql; do sed -E '/^create extension/d' "$f" | $P -f - ; done
$P -f tests/db_test.sql && echo 'db: OK'
psql -qX -d postgres -c "drop database $DB"
