#!/usr/bin/env bash
# Pulls a backup of the Pi (database + data/) to this machine (D-009).
#   pull.sh            a backup now
#   pull.sh --if-due   only when the newest one here is older than MAX_AGE_DAYS; what the timer
#                      of deploy/backup/install.sh runs, a few minutes after boot and every 6 hours
#
# Nothing is written to the Pi's card: pg_dump runs on the Pi and streams over ssh.
# Settings (all optional) in ~/.config/lunabitat-backup.env:
#   PI=glowo@pi5                       ssh target of the Pi (needs key login)
#   PI_REPO=Programming/lunabitat      the checkout on the Pi, relative to its home
#   BACKUP_DIR=$HOME/lunabitat-backups
#   MAX_AGE_DAYS=2                     how old the newest backup may be
#   WARN_DAYS=7                        when pulling fails and the newest is older than this, the desktop says so
#   KEEP=28                            database dumps to keep (about two months at one every two days)
set -euo pipefail

conf="${LUNABITAT_BACKUP_CONF:-$HOME/.config/lunabitat-backup.env}"
# shellcheck disable=SC1090
[ -f "$conf" ] && . "$conf"
PI="${PI:-glowo@pi5}"
PI_REPO="${PI_REPO:-Programming/lunabitat}"
BACKUP_DIR="${BACKUP_DIR:-$HOME/lunabitat-backups}"
MAX_AGE_DAYS="${MAX_AGE_DAYS:-2}"
WARN_DAYS="${WARN_DAYS:-7}"
KEEP="${KEEP:-28}"
ssh_opts=(-o BatchMode=yes -o ConnectTimeout=10)

umask 077
mkdir -p "$BACKUP_DIR/db" "$BACKUP_DIR/data"

# A dump not older than this many days, if there is one.
younger_than() { find "$BACKUP_DIR/db" -name 'lunabitat-*.dump' -mmin "-$(($1 * 1440))" | sort | tail -n 1; }

if [ "${1:-}" = --if-due ]; then
	recent="$(younger_than "$MAX_AGE_DAYS")"
	if [ -n "$recent" ]; then
		echo "nothing to do: $(basename "$recent") is less than $MAX_AGE_DAYS days old"
		exit 0
	fi
elif [ $# -gt 0 ]; then
	echo "usage: pull.sh [--if-due]" >&2
	exit 2
fi

stamp="$(date +%Y%m%d-%H%M%S)"
tmp="$BACKUP_DIR/db/.lunabitat-$stamp.dump.part"

finish() {
	local code=$?
	rm -f "$tmp"
	if [ "$code" -ne 0 ] && [ -z "$(younger_than "$WARN_DAYS")" ]; then
		echo "no backup in the last $WARN_DAYS days" >&2
		busctl --user call org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications Notify \
			'susssasa{sv}i' lunabitat 0 dialog-warning 'Lunabitat: backup failing' \
			"No backup from the Pi in the last $WARN_DAYS days. See: journalctl --user -u lunabitat-backup" 0 0 0 >/dev/null 2>&1 || true
	fi
}
trap finish EXIT

# The database URL is read on the Pi and never leaves it.
ssh "${ssh_opts[@]}" "$PI" "cd \"\$HOME/$PI_REPO/web\" && url=\$(sed -n 's/^DATABASE_URL=//p' .env | tail -n1 | sed -e 's/^[\"'\'']//' -e 's/[\"'\'']\$//') && [ -n \"\$url\" ] && pg_dump --format=custom --no-owner \"\$url\"" >"$tmp"
[ -s "$tmp" ] || { echo "empty dump" >&2; exit 1; }
# Read it through once: a dump that cannot be restored is no backup. On the Pi, whose pg_restore is
# as new as its pg_dump (an older one here refuses the file); it reads from ssh and writes nothing.
ssh "${ssh_opts[@]}" "$PI" "pg_restore --no-owner --file=/dev/null" <"$tmp" || { echo "the dump cannot be read" >&2; exit 1; }

# Pictures of submissions: a mirror. What was deleted or changed on the Pi since the last time moves to data-removed/.
if ssh "${ssh_opts[@]}" "$PI" "test -d \"\$HOME/$PI_REPO/data\""; then
	rsync -a --delete --backup --backup-dir="$BACKUP_DIR/data-removed/$stamp" -e "ssh ${ssh_opts[*]}" "$PI:$PI_REPO/data/" "$BACKUP_DIR/data/"
else
	echo "note: no data/ folder on the Pi yet" >&2
fi

# Last, so that a dump under its final name means that everything arrived.
mv "$tmp" "$BACKUP_DIR/db/lunabitat-$stamp.dump"

# Keep the newest $KEEP dumps.
find "$BACKUP_DIR/db" -name 'lunabitat-*.dump' | sort -r | tail -n +"$((KEEP + 1))" | xargs -r rm -f
echo "backup $stamp: $(du -h "$BACKUP_DIR/db/lunabitat-$stamp.dump" | cut -f1) database, $(du -sh "$BACKUP_DIR/data" | cut -f1) data"
