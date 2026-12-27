#!/usr/bin/env bash
# Makes this machine keep the backups of the Pi (D-009):
#   deploy/backup/install.sh [<ssh target of the Pi>]     e.g. glowo@192.168.1.20, or a Host of ~/.ssh/config
# A timer of your user (no sudo) looks a few minutes after boot and every 6 hours whether the newest
# backup here is older than three days, and pulls a new one if so. The script is copied out of the
# repository, so the timer does not depend on the branch that is checked out: run this again after
# a change to pull.sh.
set -euo pipefail

[ "$(id -u)" -ne 0 ] || { echo "Run this as your normal user, not root." >&2; exit 1; }
here="$(cd "$(dirname "$0")" && pwd)"
bin="$HOME/.local/share/lunabitat-backup"
units="$HOME/.config/systemd/user"
conf="$HOME/.config/lunabitat-backup.env"

mkdir -p "$bin" "$units"
install -m 755 "$here/pull.sh" "$bin/pull.sh"
if [ $# -gt 0 ]; then
	touch "$conf"
	sed -i '/^PI=/d' "$conf"
	echo "PI=$1" >>"$conf"
fi

cat >"$units/lunabitat-backup.service" <<UNIT
[Unit]
Description=Pull a lunabitat backup from the Pi when the newest one is too old
StartLimitIntervalSec=2h
StartLimitBurst=4

[Service]
Type=oneshot
ExecStart=%h/.local/share/lunabitat-backup/pull.sh --if-due
Restart=on-failure
RestartSec=10min
UNIT

cat >"$units/lunabitat-backup.timer" <<UNIT
[Unit]
Description=Look after boot and every 6 hours whether a lunabitat backup is due

[Timer]
OnStartupSec=3min
OnCalendar=*-*-* 00/6:00:00
Persistent=true

[Install]
WantedBy=timers.target
UNIT

systemctl --user daemon-reload
systemctl --user enable --now lunabitat-backup.timer
# Without lingering, a user's timers run only while the user is logged in.
[ "$(loginctl show-user "$USER" -p Linger --value 2>/dev/null)" = yes ] || loginctl enable-linger || echo "note: the timer runs only while you are logged in" >&2

echo "Installed. A backup now:"
"$bin/pull.sh"
systemctl --user list-timers lunabitat-backup.timer --no-pager
