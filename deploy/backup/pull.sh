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
#   MAX_AGE_DAYS=3                     how old the newest backup may be
#   WARN_DAYS=7                        when pulling fails and the newest is older than this, the desktop says so
#   KEEP_DAYS=56                       how far back the database dumps go
#   KEEP_MIN=5                         the newest ones that stay, however old they are
#
# When a table that only ever grows has fewer rows than in the backup before, the desktop says so and
# nothing is deleted any more, until the file CHECK-ME.txt in BACKUP_DIR is taken away.
set -euo pipefail

conf="${LUNABITAT_BACKUP_CONF:-$HOME/.config/lunabitat-backup.env}"
# shellcheck disable=SC1090
[ -f "$conf" ] && . "$conf"
PI="${PI:-glowo@pi5}"
PI_REPO="${PI_REPO:-Programming/lunabitat}"
BACKUP_DIR="${BACKUP_DIR:-$HOME/lunabitat-backups}"
MAX_AGE_DAYS="${MAX_AGE_DAYS:-3}"
WARN_DAYS="${WARN_DAYS:-7}"
KEEP_DAYS="${KEEP_DAYS:-56}"
KEEP_MIN="${KEEP_MIN:-5}"
ssh_opts=(-o BatchMode=yes -o ConnectTimeout=10)

umask 077
mkdir -p "$BACKUP_DIR/db" "$BACKUP_DIR/data"
hold="$BACKUP_DIR/CHECK-ME.txt"

# A warning on the desktop, if there is one: notify "title" "text".
notify() {
	busctl --user call org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications Notify \
		'susssasa{sv}i' lunabitat 0 dialog-warning "$1" "$2" 0 0 0 >/dev/null 2>&1 || true
}
if [ -e "$hold" ]; then
	echo "not deleting old backups: see $hold" >&2
	notify 'Lunabitat: xem lại bản sao lưu' "Lịch sử trên Pi có vẻ bị mất bớt. Đọc $hold"
fi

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
rows="$BACKUP_DIR/db/.lunabitat-$stamp.rows.part"

finish() {
	local code=$?
	rm -f "$tmp" "$rows"
	if [ "$code" -ne 0 ] && [ -z "$(younger_than "$WARN_DAYS")" ]; then
		echo "no backup in the last $WARN_DAYS days" >&2
		notify 'Lunabitat: không sao lưu được' "Đã hơn $WARN_DAYS ngày chưa lấy được bản sao từ Pi. Xem: journalctl --user -u lunabitat-backup"
	fi
}
trap finish EXIT

# The database URL is read on the Pi and never leaves it.
ssh "${ssh_opts[@]}" "$PI" "cd \"\$HOME/$PI_REPO/web\" && url=\$(sed -n 's/^DATABASE_URL=//p' .env | tail -n1 | sed -e 's/^[\"'\'']//' -e 's/[\"'\'']\$//') && [ -n \"\$url\" ] && pg_dump --format=custom --no-owner \"\$url\"" >"$tmp"
[ -s "$tmp" ] || { echo "empty dump" >&2; exit 1; }
# Read it through once and count the rows of each table: a dump that cannot be restored is no backup.
# On the Pi, whose pg_restore is as new as its pg_dump (an older one here refuses the file); it reads
# from ssh and writes nothing.
ssh "${ssh_opts[@]}" "$PI" "pg_restore --no-owner --data-only --file=-" <"$tmp" | awk '
	!copying && /^COPY / { table = $2; sub(/^public\./, "", table); n[table] = 0; copying = 1; next }
	copying && /^\\\.$/ { copying = 0; next }
	copying { n[table]++ }
	END { for (table in n) print table, n[table] }' | sort >"$rows" || { echo "the dump cannot be read" >&2; exit 1; }
[ -s "$rows" ] || { echo "no table in the dump" >&2; exit 1; }

# Pictures of submissions: a mirror. What was deleted or changed on the Pi since the last time moves to data-removed/.
if ssh "${ssh_opts[@]}" "$PI" "test -d \"\$HOME/$PI_REPO/data\""; then
	rsync -a --delete --backup --backup-dir="$BACKUP_DIR/data-removed/$stamp" -e "ssh ${ssh_opts[*]}" "$PI:$PI_REPO/data/" "$BACKUP_DIR/data/"
else
	echo "note: no data/ folder on the Pi yet" >&2
fi

# The history only grows. Fewer rows than last time in any other table than these three, whose rows come
# and go, means that something was lost on the Pi: then the older backups are the good ones.
before="$(find "$BACKUP_DIR/db" -name 'lunabitat-*.rows' | sort | tail -n 1)"
if [ -n "$before" ]; then
	lost="$(awk 'NR == FNR { old[$1] = $2; next } { new[$1] = $2 }
		END { for (t in old) if (t !~ /^(sessions|open_problems|submission_files)$/ && new[t] + 0 < old[t]) printf "  %s: %d -> %d\n", t, old[t], new[t] }' "$before" "$rows" | sort)"
	if [ -n "$lost" ]; then
		{
			echo "Bản sao lưu $stamp có ít dòng hơn bản trước đó ($(basename "$before" .rows)):"
			echo "$lost"
			echo
			echo "Lịch sử trên Pi có thể đã bị mất một phần. Các bản cũ trong $BACKUP_DIR/db được giữ lại, không bản nào bị xoá."
			echo "Cách khôi phục: DEPLOY.md, mục Backups. Xem xong thì xoá file này, máy sẽ dọn bản cũ như trước."
			echo
		} >>"$hold"
		echo "fewer rows than in $(basename "$before" .rows):" >&2
		echo "$lost" >&2
		notify 'Lunabitat: xem lại bản sao lưu' "Lịch sử trên Pi có vẻ bị mất bớt. Đọc $hold"
	fi
fi

# Last, so that a dump under its final name means that everything arrived.
mv "$rows" "$BACKUP_DIR/db/lunabitat-$stamp.rows"
mv "$tmp" "$BACKUP_DIR/db/lunabitat-$stamp.dump"

# Dumps older than $KEEP_DAYS days go, except the newest $KEEP_MIN.
if [ ! -e "$hold" ]; then
	find "$BACKUP_DIR/db" -name 'lunabitat-*.dump' | sort -r | tail -n +"$((KEEP_MIN + 1))" | while read -r old; do
		if [ -n "$(find "$old" -mmin "+$((KEEP_DAYS * 1440))")" ]; then
			rm -f "$old" "${old%.dump}.rows"
		fi
	done
fi
echo "backup $stamp: $(du -h "$BACKUP_DIR/db/lunabitat-$stamp.dump" | cut -f1) database, $(du -sh "$BACKUP_DIR/data" | cut -f1) data, $(find "$BACKUP_DIR/db" -name 'lunabitat-*.dump' | wc -l) kept"
